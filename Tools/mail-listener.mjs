import { execFile } from "node:child_process"
import { watch } from "node:fs"
import { isAbsolute, join } from "node:path"
import { promisify } from "node:util"

const execute = promisify(execFile)

// Only install from a trusted private workspace. Never pass mail content to the host.
export async function listen(ctx, binding) {
  const { root, python, company, actor, employee, appointment, sessionID, until, wake } = binding
  const expires = Date.parse(until)
  if (root !== ctx.location.directory || !isAbsolute(root) || !isAbsolute(python) ||
      !/^EMP-\d{4,}$/.test(actor) || !/^ses_[a-zA-Z0-9_-]+$/.test(sessionID) ||
      !Number.isFinite(expires) || expires <= Date.now()) throw Error("Invalid mail binding")
  const command = [join(root, "Tools/notice.py"), "--company", company, "--actor", actor,
    "--employee", employee, "--appointment", appointment, "--until", until]
  const run = async (extra = []) => (await execute(python, [...command, ...extra],
    { cwd: root, timeout: extra.length ? 110000 : 10000 })).stdout
  const entry = ctx.session.instructions.entry
  const key = "company.mail"
  let closed = false, running = false, dirty = false, waking = false
  let watcher, timer, directory
  const live = () => !closed && Date.now() < expires
  const clear = () => entry.remove({ sessionID, key }).catch(() => console.warn("Mail entry cleanup failed"))
  function close() {
    closed = true
    clearInterval(timer)
    watcher?.close()
    return clear()
  }
  async function refresh() {
    if (!live()) return close()
    if (running) { dirty = true; return }
    running = true
    try {
      const state = JSON.parse(await run())
      if (!live()) return
      if (state.directory !== directory || !Number.isSafeInteger(state.count)) throw Error("Invalid mailbox")
      if (state.count) {
        await entry.put({ sessionID, key,
          value: `Unread company mail: ${state.count}. Verify identity and check your authorized inbox at the next safe break. No work is authorized.` })
      } else await clear()
      if (!live()) return await clear()
      if (state.count && wake?.enabled === true && !waking && typeof wake.sender === "string" &&
          typeof wake.since === "string" && Date.parse(wake.since) <= Date.now()) {
        waking = true
        run(["--wake-on-message", "--sender", wake.sender, "--since", wake.since])
          .catch(() => console.warn("Check local mail draft attempt before retrying"))
          .finally(() => { waking = false })
      }
    } catch {
      console.warn("Mail notice degraded; check inbox manually")
      await clear()
    } finally {
      running = false
      if (dirty && live()) { dirty = false; void refresh() }
    }
  }
  directory = JSON.parse(await run()).directory
  await ctx.session.get({ sessionID })
  watcher = watch(directory, (_, file) => {
    if (!file || file === `${actor}.signal`) void refresh()
  })
  watcher.on("error", () => console.warn("Mail watcher offline; using reconciliation checks"))
  timer = setInterval(refresh, 60000)
  await refresh()
  return close
}
