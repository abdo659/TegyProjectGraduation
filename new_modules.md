
# Chapter 4 — Additional Modules: Favourites, Tickets, and Profile

---

## 4.3.8 Favourites Module

**Feature Directory:** `lib/features/ticket/` (shared with Ticket module)

The Favourites module allows authenticated attendees to maintain a personalized list of events they have marked as favourite. The feature is lightweight by design — it consists of a single repository method and a single Cubit, making it one of the most focused modules in the application.

**State Management: `FavCubit`**

`FavCubit` exposes a single method `getFavEvents()`, which emits three states:

- `FavLoading` — emitted immediately to show a loading indicator.
- `FavSuccess(favEvents)` — emitted when the repository returns a populated `List<FavEventModel>`.
- `FavError(errorMessage)` — emitted when either a `ServerFailure` or a network-level exception is caught by the repository.

**Data Layer: `FavRepoImpl`**

`FavRepoImpl` calls `GET /Events/GetFavouriteEvents` via the shared `Api` class with the authenticated `kToken`. The raw JSON response is parsed through `FavEventsResponse.fromJson()`, which handles two slightly different response envelope formats from the backend — one using a `messages` array field and another using a single `message` string field — by making both fields optional in the model constructor.

**Data Model: `FavEventModel`**

Each item in the favourites list is parsed into a `FavEventModel` containing:

| Field | Type | Description |
|---|---|---|
| `id` | `int` | Event identifier |
| `name` | `String` | Event display name |
| `price` | `double?` | Ticket price |
| `coverImageUrl` | `String?` | Event cover image URL |
| `startDate` | `String` | Event start date |
| `averageRating` | `double?` | Average attendee rating |
| `city` | `String` | Event city |
| `loveCount` | `int?` | Total number of users who favourited the event |

The `loveCount` field provides social proof directly on the favourites card. The `isLovedByUser` flag (present on the `Ticket` model) drives the heart icon toggle state on event cards throughout the application.

As illustrated in Figure 4.20a, the favourites data flow is as follows:

```mermaid
---
title: "Figure 4.20a: Favourites Module Data Flow"
---
flowchart LR
    UI(["FavouritesView"])
    C{{"FavCubit\ngetFavEvents"}}
    R[/"FavRepoImpl\nGET GetFavouriteEvents"/]
    M["FavEventsResponse.fromJson\nList of FavEventModel"]
    S["FavSuccess\nfavEvents list"]

    UI --> C --> R --> M --> S --> UI
```

**Figure 4.20a: Favourites Module Data Flow**

The favourites view displaying the user's saved events is shown in Figure 4.22.

**[INSERT SCREENSHOT — Figure 4.22: Favourites View Showing the User's Saved Events List]**

**Figure 4.22: Favourites View Showing the User's Saved Events List**

---

## 4.3.9 My Tickets Module

**Feature Directory:** `lib/features/ticket/`

The My Tickets module provides attendees with a complete view of all tickets they have purchased. It supports three distinct operations managed by `TicketCubit`: purchasing a ticket, listing all owned tickets, and viewing the full details of a single ticket including its QR code.

**State Management: `TicketCubit`**

`TicketCubit` exposes three asynchronous methods, each following the standard `emit Loading → fold result → emit Success/Failure` pattern:

- **`addTicket(eventId, quantity, features_ids)`** — Creates a new ticket purchase order. The request body includes the target `eventId`, the number of tickets (`quantity`), and a `featuresId` list of integer IDs for any selected feature add-ons. On success, it emits `AddTicketSuccess(addTicketModel)`.

- **`get_my_tickets()`** — Fetches the full list of tickets owned by the authenticated user. The response is parsed through `MyTicketsResponse.fromJson()`, extracting the typed `List<Ticket>` from the `data` field. On success, it emits `GetMyTicketSuccess(myTickets)`.

- **`get_ticket_info(ticketId)`** — Fetches the complete details of a single ticket, including the data needed to render the QR code widget. On success, it emits `GetTicketInfoSuccess(ticketInfo)`.

**Data Model: `Ticket`**

Each ticket in the list is represented as a `Ticket` object with the following typed fields:

| Field | Type | Description |
|---|---|---|
| `ticketId` | `int` | Unique ticket identifier used for QR generation |
| `eventId` | `int` | Associated event identifier |
| `eventName` | `String` | Display name of the event |
| `eventDate` | `DateTime` | Parsed event date |
| `location` | `String?` | Physical event location |
| `price` | `double?` | Ticket price paid |
| `status` | `String` | Ticket status (e.g., `active`, `used`) |
| `coverImageUrl` | `String?` | Event cover image for the ticket card |
| `isLovedByUser` | `bool` | Whether the user has favourited this event |

**Pagination**

The `MyTicketsResponse` wrapper model includes a `Meta` object (`currentPage`, `totalPages`, `hasNextPage`, `hasPreviousPage`) enabling the view to implement a paginated load-more experience consistent with the review module's pattern.

As illustrated in Figure 4.20b, the ticket module data flow is as follows:

```mermaid
---
title: "Figure 4.20b: My Tickets Module Data Flow"
---
flowchart TD
    A(["MyTicketsView"])
    B{{"TicketCubit\nget_my_tickets"}}
    C[/"TicketRepoImpl\nGET GetMyTickets"/]
    D["MyTicketsResponse.fromJson\nList of Ticket"]
    E["GetMyTicketSuccess"]

    F(["TicketDetailView"])
    G{{"TicketCubit\nget_ticket_info"}}
    H[/"GET GetTicketInfo/ticketId"/]
    I["TicketInfoModel"]
    J["GetTicketInfoSuccess\nQR Code rendered"]

    A --> B --> C --> D --> E --> A
    A -->|"tap ticket"| F --> G --> H --> I --> J --> F
```

**Figure 4.20b: My Tickets Module — List and Detail Data Flow**

The My Tickets view displaying purchased tickets with their QR codes is shown in Figure 4.23.

**[INSERT SCREENSHOT — Figure 4.23: My Tickets View Showing Purchased Ticket Cards]**

**Figure 4.23: My Tickets View Showing Purchased Ticket Cards**

---

## 4.3.10 User Profile Module

**Feature Directory:** `lib/features/settings/`

The User Profile module allows authenticated users to view and edit their personal information. It is managed by `UserInfoCubit`, which communicates with `UserInfoRepoImpl` and handles two sequential API calls during the profile load phase.

**State Management: `UserInfoCubit`**

`UserInfoCubit` exposes three methods:

**`getUserInfo()`** — This is the primary load method and is notable for its two-step sequential fetch pattern. It first calls `getUserInfo()` on the repository to retrieve the user's personal profile data, then immediately calls `getCurrentUserId()` to retrieve the user's numeric ID from a separate endpoint. Only after both calls succeed are the results merged into a single complete `User` object, which is then emitted as `UserInfoSuccess`. This two-step pattern exists because the profile endpoint does not return the user's ID directly.

**`editUserInfo(User user)`** — Sends a `PUT` request to `ApplicationUser/EditUser` with the updated user fields. The request body includes `id`, `firstName`, `lastName`, `gender`, `city`, `age`, `userImage` (base64-encoded string), and `email`. A noteworthy implementation detail is the gender value normalization: the backend's API uses the non-standard string `"maile"` for male. The repository converts `"male"` → `"maile"` on write and `"maile"` → `"male"` on read, ensuring the rest of the application always works with the normalized string.

**`getCurrentUserId()`** — A standalone method to fetch only the user's ID when the full profile data is not required.

**Data Model: `User`**

The profile is represented by the `User` model with the following fields:

| Field | Type | Description |
|---|---|---|
| `id` | `String` | User's unique identifier |
| `firstName` | `String` | User's first name |
| `lastName` | `String` | User's last name |
| `gender` | `String` | Normalized gender string (`"male"` or `"female"`) |
| `city` | `String` | User's city of residence |
| `age` | `int` | User's age |
| `userImage` | `String?` | Base64-encoded profile picture string |
| `email` | `String` | User's email address |
| `isVerified` | `bool` | Whether the account has been verified |

The `User` model implements both `fromJson()` for deserialization and `toJson()` for serialization, enabling it to be used in both the fetch and edit flows without transformation.

As illustrated in Figure 4.20c, the profile module data flow is as follows:

```mermaid
---
title: "Figure 4.20c: User Profile Module Data Flow"
---
flowchart TD
    A(["ProfileView"])
    B{{"UserInfoCubit\ngetUserInfo"}}
    C[/"GET GetUserInfo"/]
    D[/"GET CurrentUserId"/]
    E["Merge into\nComplete User object"]
    F["UserInfoSuccess"]

    G{{"UserInfoCubit\neditUserInfo"}}
    H[/"PUT EditUser\ngender normalization"/]
    I["EditUserInfoSuccess"]

    A --> B --> C --> E
    B --> D --> E
    E --> F --> A
    A -->|"user submits edit form"| G --> H --> I --> B
```

**Figure 4.20c: User Profile — Load and Edit Data Flow**

The user profile view displaying personal information and the edit form is shown in Figure 4.24.

**[INSERT SCREENSHOT — Figure 4.24: Profile View Showing User Information and Edit Form]**

**Figure 4.24: Profile View Showing User Information and Edit Form**
