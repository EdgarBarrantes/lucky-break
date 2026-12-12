# Fact bank (fictional example: Maya Ortiz)

## parcelwise-event-pipeline
- when: 2022 to 2024
- where: Parcelwise
- tags: backend, data pipelines, event-driven, kafka, python, postgresql, streaming, tracking, reliability, architecture, migration
- status: confirmed
- fact: Led the move of parcel tracking from nightly batch jobs to an event pipeline on Kafka, with Python consumers writing to PostgreSQL. Designed the event schema with the mobile team and ran both systems side by side for six weeks before switching.
- numbers: tracking updates went from up to 24 hours late to under a minute; about 2 million events a day
- cv: Led the move of parcel tracking from nightly batches to a Kafka event pipeline (Python, PostgreSQL), cutting update delay from up to a day to under a minute at about 2 million events a day.
- story: Ran old and new side by side and compared outputs daily; found two edge cases (returns, split parcels) before customers did. Learned that the cutover plan matters more than the new code.

## parcelwise-pricing-api
- when: 2021 to 2023
- where: Parcelwise
- tags: api design, rest, fastapi, python, pricing, product, customers, performance, caching, redis
- status: confirmed
- fact: Built and own the route-pricing API that the sales team and partner integrations call for quotes. FastAPI service with Redis caching. Worked directly with sales to understand which quotes were slow and why.
- numbers: p95 response from about 2 s to 300 ms after caching and query fixes
- cv: Built and own the route-pricing API (FastAPI, Redis) used by sales and partner integrations; brought p95 response time from about 2 s to 300 ms.

## parcelwise-oncall-mentoring
- when: 2021 to present
- where: Parcelwise
- tags: on-call, incident response, mentoring, leadership, code review, postmortems, team
- status: confirmed
- fact: In the on-call rotation for the platform team; wrote the incident runbook template the team still uses. Mentored two junior engineers through their first year, including weekly code-review pairing.
- cv: Mentored two junior engineers through their first year and wrote the team's incident runbook template.

## parcelwise-failure-migration
- when: 2023
- where: Parcelwise
- tags: failure, mistake, incident, database migration, postgresql, lessons
- status: confirmed
- fact: A schema migration she wrote locked a large PostgreSQL table during business hours and stalled quote requests for about 20 minutes. She rolled it back, rewrote it as a batched online migration, and added a migration checklist (lock checks, timing, rollback) to code review.
- story: Owned it in the postmortem the same day. Now every migration on a big table gets a lock check and a rollback plan before review.

## kestrel-booking-api
- when: 2018 to 2021
- where: Kestrel Health
- tags: healthcare, api, django, python, integrations, hl7, fhir, gdpr, privacy, postgresql, booking
- status: confirmed
- fact: Built the appointment booking API for clinics (Django, PostgreSQL) and its integration with two hospital systems over HL7 FHIR. Worked with the data protection officer on GDPR access logging.
- cv: Built the clinic appointment booking API (Django, PostgreSQL) and its HL7 FHIR integrations with two hospital systems, with GDPR-compliant access logging.

## brightcode-web
- when: 2015 to 2018
- where: Brightcode (agency)
- tags: web development, php, javascript, clients, agency
- status: confirmed
- fact: Built client websites and small web apps in PHP and JavaScript for local businesses.

## pg-backfill
- when: 2024
- where: open source
- tags: open source, postgresql, python, tooling, migrations
- status: confirmed
- fact: Wrote pg-backfill, a small open-source Python tool for running batched PostgreSQL backfills with progress and safe pauses; came out of the migration incident.
- cv: Wrote pg-backfill, an open-source Python tool for batched, pausable PostgreSQL backfills.

## leaving-parcelwise
- when: 2026
- where: Parcelwise
- tags: reason for leaving, why are you leaving
- status: private
- fact: Parcelwise is being acquired and the platform team will move to another country; she doesn't want to relocate.
- answer: "Parcelwise is being acquired and the team is moving countries; I'd like to stay in Lisbon."
