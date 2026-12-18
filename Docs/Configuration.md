# Configuration order

Apply host access restrictions first, then mandatory company policy, permitted temporary task overrides, employee defaults and company defaults. A narrow project restriction survives every override.

Config/Company.toml sets language, coordinator and defaults. Config/Models.toml contains both providers and model aliases. Replace placeholder bindings only in an authorized environment. Config.toml in each role references aliases and shared skills. A temporary override expires with its task.
