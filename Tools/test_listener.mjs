import assert from "node:assert/strict"
import { execFileSync } from "node:child_process"
import { once, EventEmitter } from "node:events"
import { listen } from "./mail-listener.mjs"

const binding = JSON.parse(process.env.TRIAL)
const { root, python, actor, sessionID } = binding
const changes = new EventEmitter()
const entries = new Map()
const ctx = {
  location: { directory: root },
  session: {
    get: async ({sessionID}) => ({sessionID}),
    instructions: { entry: {
      async put({ sessionID, value }) {
        entries.set(sessionID, value)
        changes.emit("put")
      },
      async remove({ sessionID }) {
        if (entries.delete(sessionID)) changes.emit("clear")
      },
    } },
  },
}
const cli = (...args) => execFileSync(python, ["Tools/pilot.py", ...args],
  {cwd: root, input: "sensitive body", encoding: "utf8"})
const other = {...binding, actor:"EMP-0001", sessionID:"ses_other", appointment:"APT-0001",
  employee:execFileSync(python, ["-c", `import tomllib;print(tomllib.load(open("Company/Registry.toml","rb"))["employees"]["EMP-0001"]["uuid"])`],
    {cwd:root, encoding:"utf8"}).trim()}
const stopOther = await listen(ctx, other)
let stop = await listen(ctx, binding)
try {
  const alert = once(changes, "put", {signal: AbortSignal.timeout(5000)})
  const start = performance.now()
  cli("send","PRJ-0001","TSK-0001-001","--as","FOUNDER","--to",actor,"--id","MSG-test")
  await alert
  console.log("File signal to mock session (ms):", Math.round(performance.now()-start))
  assert.deepEqual([...entries.keys()], [sessionID])
  assert(!entries.get(sessionID).includes("sensitive"))
  assert.equal(JSON.parse(cli("status","PRJ-0001","--as","FOUNDER","--id","MSG-test")).state,"queued")
  const clear = once(changes, "clear", {signal: AbortSignal.timeout(5000)})
  cli("ack","PRJ-0001","--as",actor,"--id","MSG-test","--read")
  await clear
  await stop()
  cli("dm","--as","FOUNDER","--to",actor,"--id","MSG-offline")
  stop = await listen(ctx, binding)
  assert.deepEqual([...entries.keys()], [sessionID])
} finally {
  await stop()
  await stopOther()
}
