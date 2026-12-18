# API

PUT /notes/{id} carries revision and content. Scope the ID to the authenticated owner. Repeat the same revision and body to recover the prior acknowledgement. Return 409 on conflicting content.
