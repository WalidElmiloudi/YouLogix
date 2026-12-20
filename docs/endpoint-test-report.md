# Endpoint test report

Tested 2026-12-20 at commit `b9b971c`. Everything below the status section describes the code **before** the fixes.

## Status after the fixes (2026-12-20)

All 56 non-chatbot routes were retested on a temporary database and work, including a full delivery from creation to `delivered`.

To apply on an existing database: `alembic upgrade head`, then `python -m scripts.create_admin` for the first admin.

Not changed:
- **Chatbot** (V12, V13, mounting, `CHATBOT_API_URL`): waiting for the vLLM service.
- **S3:** any logged-in user can still look up a package by tracking number.
- **S6:** any sender can still edit any recipient, because recipients have no owning sender.
- **Sender profiles:** any role can still create one.
- **Notifications:** nothing creates them yet; this is a missing feature.

Behaviour changes to know about:
- Deliverymen no longer have `email` or `address` in the API; the database never had these columns.
- `PATCH /users/{id}` rejects `role` and `is_active`, which have their own endpoints.
- A `null` value in a profile, area, user or package update is ignored.
- Delivered and cancelled packages can no longer be edited.
- `limit` must be between 1 and `MAX_PAGE_SIZE`.
- Failed login returns 401, and an inactive account returns 403.

## Result

**The API does not start.** Importing `app.main` raises an `AttributeError`, so no endpoint is reachable today.
With that one problem worked around, every request that loads a user still returns 500, because the database models are misconfigured.

With both startup blockers worked around and the missing assignments table created:

| | Routes |
|---|---|
| Main success case works | 38 |
| Main success case is broken | 18 |
| Never mounted (chatbot) | 2 |
| **Total** | **58** |

Some of the 38 working routes still have error-handling or access-control problems, listed below.

## How it was tested

The tests ran on a scratch copy of the project with a temporary PostgreSQL 16 database built from the Alembic migrations.
The project code and the real `youlogix_db` database were not touched. Test data was inserted with SQL, because several create endpoints do not work.

Each blocker hides the ones behind it, so the tests ran in stages. Workarounds were applied only to the copy.

| Stage | Workaround in the copy | Outcome |
|---|---|---|
| 0 | None | App does not start |
| 1 | Added `CORS_ORIGINS` | 106 of 112 calls did not give the expected result |
| 2 | Also corrected the model relationships | 48 of 112 |
| 3 | Also created `delivery_assignments`, mounted the chatbot and added `CHATBOT_API_URL` | 42 of 117 |

Stages 1 to 3 used FastAPI's in-process test client. The chatbot was tested with its service down and with a mock, not with a real AI service.
A few expected results are judgement calls about intended behaviour; these are marked "confirm intent".

## 1. Blockers

### B1. The app crashes on startup
`app/main.py:32` reads `settings.CORS_ORIGINS`, which is not defined in `app/core/config.py`. Adding it to `.env` alone will not help, because undeclared settings are ignored.

### B2. Broken model relationships make every user lookup return 500
Models use `back_populates` with properties that do not exist on the other model. For example, `Sender.user` points to `User.sender`, which is missing. This breaks register, login and every authenticated endpoint.

Missing properties:
- `User`: `sender`, `recipient`, `deliveryman`, `notifications`
- `Area`: `deliverymen`, `packages`
- `Sender` and `Recipient`: `packages`
- `Deliveryman`: `delivery_assignment`
- `Package`: `history_status`, `delivery_assignment`, `notifications`

`app/modules/packages/models.py:93` also has a typo: `aria = relationship("Aria", ...)` should refer to `Area`.

### B3. No migration creates `delivery_assignments`
`alembic/env.py` does not import `DeliveryAssignment`, so no migration was generated and `alembic check` wrongly reports no changes. On a migrated database, assignment queries return 500, and so does a deliveryman opening a package.

### B4. Registration does not save the user
`POST /auth/register` returns 200 with a user id, but nothing is committed (`app/modules/auth/service.py:30`). The table had 0 matching rows afterwards and login failed.

### B5. There is no way to create the first admin
Registration always assigns the `recipient` role, and only an admin can change roles. The repository has no seed script, so the first admin must be created directly in the database.

## 2. Security

| ID | Problem | Location |
|---|---|---|
| S1 | **`POST /auth/register` returns the `password_hash`.** The route has no `response_model`. | `auth/router.py:20` |
| S2 | Users without permission get **500 instead of 403**, due to the typo `HTPP_402_FORBIDDEN`. Access is still denied. Affects every role-restricted route. | `core/dependencies.py:64` |
| S3 | Any logged-in user can read any package by tracking number, including its address. A sender blocked from `/packages/1` could read it through `/packages/tracking/YEX-1`. *Confirm intent.* | `packages/service.py:122` |
| S4 | A recipient can read any package by id, including packages that are not theirs. | `packages/service.py:75` |
| S5 | Any logged-in user can read any package's history. | `history/router.py:13`, `:22` |
| S6 | Any sender can edit any recipient's details. Tested by changing the address of an unrelated recipient. *Confirm intent.* | `recipients/router.py:46` |

## 3. Broken endpoints

These fail even with a valid request and the correct role, after the blockers are worked around.

| Endpoint | Result | Cause |
|---|---|---|
| `POST /auth/register` | 200, not saved | See B4 |
| `POST /senders/` | 500 | `db.add(Sender)` adds the class, not the `sender` object (`senders/repository.py:28`) |
| `GET /senders/{id}` | Always 404 | `get_by_id` has no `return` (`senders/repository.py:7`) |
| `POST /recipients/` | 500 | Service passes a `Recipient`, but the repository expects a dict (`recipients/repository.py:23`) |
| `POST /deliverymen/` | 500 | Router does not pass `current_user` (`deliverymen/router.py:24`) |
| `GET /deliverymen/` | 500 | Router passes `skip` and `limit`; the service accepts neither (`deliverymen/service.py:95`) |
| `GET /deliverymen/me` | 500 | Response requires `email` and `address`, which the model does not have |
| `GET /deliverymen/{id}` | 500 | Same as above |
| `PATCH /deliverymen/{id}` | 500 | Router does not pass `deliveryman_id` (`deliverymen/router.py:61`) |
| `PATCH /deliverymen/{id}/area` | 500 | Service reads `.id` on an integer (`deliverymen/service.py:45`) |
| `POST /packages/` | 500 | Service passes a `Package`, but the repository expects a dict (`packages/repository.py:88`) |
| `GET /packages/my` | 500 | Calls `get_by_sender`; the function is named `get_by_sender_id` (`packages/service.py:147`) |
| `GET /packages/recipient/{id}` | 500 | Calls `get_by_recipient`; the function is named `get_by_recipient_id` (`packages/service.py:159`) |
| `PATCH /packages/{id}/status` | 500 | Reads `data.status`; the field is `new_status` (`packages/service.py:212`) |
| `PATCH /packages/{id}/cancel` | 500 | Service passes a `HistoryStatus`, but the repository expects a dict (`history/repository.py:19`) |
| `POST /assignments/` | 500 | Router does not pass `current_user` (`assignments/router.py:20`) |
| `GET /assignments/{id}` | 500 | Router does not pass `current_user` (`assignments/router.py:55`) |
| `GET /assignments/deliveryman/{id}` | Wrong data or 404 | The deliveryman id is treated as a user id (`assignments/service.py:124`) |
| `POST /chatbot/message`, `GET /chatbot/health` | Not reachable | Router is not included in `main.py`. Importing it also crashes, because `CHATBOT_API_URL` is not a setting (`chatbot/client.py:6`) |

As a result, the core flow (create a package, assign it, update its status, deliver it) cannot be completed through the API.

### Likely next failures
Found by reading the code, not by running it, because the errors above stop execution first:

- `POST /deliverymen/` would replace the submitted `user_id` with the admin's own id (`deliverymen/service.py:25`).
- It would then fail, because `email` and `address` are not `Deliveryman` columns.
- `PATCH /packages/{id}/status` would hit the same history error as cancel.

## 4. Validation and error handling

| ID | Request | Actual | Expected |
|---|---|---|---|
| V1 | Login with a wrong password or an inactive account | 409 | 401 or 403 |
| V2 | `GET /users/?skip=-1`; other lists also lack limits on `skip` | 500 | 422 |
| V3 | `GET /users/?limit=100000`; `MAX_PAGE_SIZE` is never used | 200 | Capped or 422 |
| V4 | `GET /users/99999999999` (too large for the id column) | 500 | 404 or 422 |
| V5 | `PATCH /users/{id}` with `email: null` | 500 | 422 |
| V6 | `PATCH /users/{id}` with `role` or `is_active` | 200, silently ignored | Applied or rejected |
| V7 | `PATCH /senders/me` with an email already in use | 500 | 409 |
| V8 | `POST /areas/` with a 50-character city (schema allows 100, column allows 30) | 500 | 422 |
| V9 | `POST /senders/` without `user_id`, which the server overwrites anyway | 422 | Field not required |
| V10 | `PATCH /packages/{id}` on a delivered package. *Confirm intent.* | 200 | 400 |
| V11 | `GET /history/package/999` (package does not exist) | 200, `[]` | 404 |
| V12 | Chatbot service is down | 500 | 502 or 503 |
| V13 | Blank chatbot message | 500 | 422 |

## 5. Other observations

- **Logs are never written.** `app/core/logging.py:52` uses `"handler"` instead of `"handlers"`. The log file stayed at 0 bytes.
- **No notification is ever created.** Nothing calls `create_notification`, so the notification endpoints work but would always be empty.
- **Any role can attempt to create a sender profile.** `POST /senders/` has no role check.
- `AreaResponse` leaves out `is_active`, so clients cannot see whether an area is active.
- `POST /senders/` is set to return 200; the other create endpoints return 201.
- The `AI_*` settings are required but unused; the chatbot reads `CHATBOT_API_URL` instead.
- The existing test suite has 1 pass and 1 failure: `test_jwt_token` calls `assertEqual()` with no arguments. There are no endpoint tests.

## 6. What works

After the blockers are worked around:

- **System:** `/` and `/health` (these need only B1)
- **Auth:** login and `/auth/me`, including rejection of missing, invalid and expired tokens and inactive users
- **Users:** all 6 routes
- **Senders:** list, get own profile, update own profile
- **Recipients:** list, get, update
- **Areas:** all 7 routes
- **Packages:** list, get by id, get by tracking number, update
- **History:** both routes
- **Assignments:** own list, list by package, end, reassign (these also need B3)
- **Notifications:** all 5 routes
- **Chatbot:** both routes responded correctly with a mock service once mounted and configured

## 7. Suggested fix order

1. B1, B2 and B3, so the app starts and can query its tables.
2. B4, S1 and S2: registration, the password hash leak and the 403 typo.
3. The broken endpoints in section 3, starting with packages and assignments.
4. Access rules S3 to S6, after confirming the intended behaviour.
5. Validation and the remaining observations, with endpoint tests to prevent regressions.
