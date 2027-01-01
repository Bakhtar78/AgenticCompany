import { Plugin } from "@opencode/plugin"
import { listen } from "./mail-listener.mjs"

export default Plugin.define({
  id: "company-mail",
  async setup(ctx) {
    const bindings = ctx.options?.bindings
    if (!Array.isArray(bindings)) return
    const stops = []
    const actors = new Set()
    const sessions = new Set()
    try {
      for (const binding of bindings) {
        if (actors.has(binding.actor) || sessions.has(binding.sessionID)) throw Error("Duplicate mail binding")
        actors.add(binding.actor)
        sessions.add(binding.sessionID)
        stops.push(await listen(ctx, binding))
      }
    } catch (error) {
      await Promise.all(stops.map(stop => stop()))
      throw error
    }
    return async () => { await Promise.all(stops.map(stop => stop())) }
  },
})
