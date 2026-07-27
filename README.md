<p align="center">
  <img src="assets/images/tegy.png" alt="TeGy Logo" width="180"/>
</p>

<h1 align="center">TeGy — Event Management App</h1>

<p align="center">
  <em>Discover, Create & Manage Events Effortlessly</em>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Flutter-3.x-02569B?logo=flutter&logoColor=white" alt="Flutter"/>
  <img src="https://img.shields.io/badge/Dart-3.x-0175C2?logo=dart&logoColor=white" alt="Dart"/>
  <img src="https://img.shields.io/badge/State_Management-BLoC-blueviolet" alt="BLoC"/>
  <img src="https://img.shields.io/badge/Architecture-Clean_Architecture-green" alt="Architecture"/>
  <img src="https://img.shields.io/badge/Platform-Android_|_iOS-lightgrey" alt="Platform"/>
</p>

---

## 📖 Overview

**TeGy** is a full-featured cross-platform event management application built with Flutter. It empowers users to discover, book, and attend events while giving organizers powerful tools to create, manage, publish, and analyze their events — all from a single, beautifully designed mobile app.

The app features an **AI-powered chatbot assistant**, **AI-driven event search**, **sentiment analysis dashboards**, integrated **payment processing**, **QR code e-tickets**, and much more.

---

## ✨ Features at a Glance

| Category | Features |
|---|---|
| 🔐 **Authentication** | Sign Up, Sign In, OTP Verification, Password Reset, Email Confirmation, Token Validation |
| 🏠 **Home & Discovery** | Personalized Welcome, Top Trips, Hot Events, Category Browsing, AI-Powered Search |
| 🎫 **Event Management** | Create, Edit, Publish, Republish Events with rich configurations |
| 📊 **Organizer Dashboard** | Revenue Tracking, Participant Lists, Viewer Stats, Sold-Out Status |
| 🤖 **AI Chatbot** | TeGy Assistant with Session Management, Chat History, JWT Auth |
| 💳 **Payments** | Payment Gateway Integration, Deep Link Callbacks, Organizer Withdrawals |
| 🎟️ **Ticketing** | QR Code E-Tickets, Booking Management, Seat Selection, Feature Add-ons |
| ❤️ **Favorites** | Save & Manage Favorite Events |
| ⭐ **Reviews & Analytics** | Sentiment Analysis, Vibe Dashboard, Mood Charts, Negative Alerts |
| 👤 **User Profile** | View & Edit Profile, User Info Sync |
| ⚙️ **Settings** | Dark/Light Theme Toggle, App Preferences |
| 🔍 **Filtering** | Calendar-Based Filtering, Price Range Slider, Category Filters |

---

## 🔐 Authentication & Onboarding

- **Animated Splash Screen** — Smooth entry animation with the TeGy branding
- **Introduction Screens** — Onboarding walkthrough for first-time users
- **Sign Up** — Full registration with first name, last name, city, age, gender, email & password
- **Sign In** — Secure login with email and password
- **OTP Verification** — PIN code input for email verification
- **Password Reset Flow** — Send reset code → Verify OTP → Set new password
- **Email Confirmation** — Verify email ownership during registration
- **Token Validation** — Automatic access token validation for persistent sessions

---

## 🏠 Home & Event Discovery

- **Personalized Welcome** — Greets users by their first name (fetched from API and cached locally)
- **Top Trips** — Curated list of trending trips/events with category-based filtering
- **Hot Events** — Highlights of the most popular events
- **AI-Powered Search** — Intelligent debounced search that uses AI to find the most relevant events based on natural language queries
- **Category Browsing** — Browse events across 23 categories:
  > Music · Sports · Arts · Technology · Education · Health · Business · Food & Drink · Trip · Community · Family · Fashion · Film · Gaming · Literature · Nature · Politics · Religion · Science · Social · Volunteerism · Festival · Event · Other
- **Share Events** — Share event details via platform share sheet
- **Like / Love Events** — Show appreciation for events with a love/like counter

---

## 🎫 Event Creation & Management

### Creating Events
- **Rich Event Form** — Title, description, URL, category selection
- **Visibility Controls** — Public (visible to all) or Private (share via link)
- **Location Settings** — Online events or physical locations with Egypt governorate/city picker and interactive map
- **Ticketing Configuration**:
  - Set ticket count and price
  - Toggle available ticket visibility
- **Date Management** — Start date, end date, and registration deadline pickers
- **Auto-Publish** — Public events are automatically published upon creation

### Event Assets
- **Image Upload** — Upload event cover images and gallery photos
- **Video Upload** — Add promotional videos to event details
- **Auto-Scrolling Gallery** — Beautiful carousel display of all event media

### Event Editing
- **Edit Event Settings** — Modify chat status, registration deadline, ticket purchase status, and ticket count
- **Feature Management** — Full CRUD (Create, Read, Update, Delete) for event features/add-ons:
  - Feature name, description, price, and participant limit
  - Add-on features that attendees can select during booking

### Event Republishing
- **Republish Workflow** — Re-launch past events with updated configurations (dates, tickets, settings)

---

## 📊 Organizer Dashboard

A comprehensive analytics dashboard for event organizers:

- **Revenue Overview**:
  - 📈 Total Money earned
  - 💰 Allowed Money (available for withdrawal)
  - Quick **Withdraw** button for payout requests
- **Event Statistics**:
  - 👥 Total Participants count
  - 👁️ Total Viewers count
  - 📅 Sold-Out Status with timestamp
- **Participant Management**:
  - Searchable participant list by username
  - Feature-based participant filtering
- **Visual Stats** — Arc painter visualizations for dashboard metrics
- **Quick Actions Bar**:
  - ✏️ **Edit** — Modify event settings
  - 🔄 **Republish** — Relaunch the event
  - ⭐ **Reviews** — View event reviews and sentiment analysis

---

## 🤖 AI Chatbot — TeGy Assistant

An intelligent, AI-powered assistant integrated directly into the app:

- **Natural Conversation** — Chat with TeGy Assistant about events, tickets, and bookings
- **JWT Authentication** — Secure, user-specific chat sessions
- **Session Management**:
  - Start new chat sessions
  - Browse chat history via side drawer
  - Delete old sessions
- **Typing Indicator** — Visual feedback when the bot is generating a response
- **Suggested Prompts** — Quick-start suggestions in Arabic:
  - 👋 "من أنت؟" (Who are you?)
  - 🤖 "كيف يمكنك مساعدتي؟" (How can you help me?)
  - 💡 "ما هي مميزاتك؟" (What are your features?)
- **Error Handling** — Graceful error display with retry functionality
- **Online Status** — Real-time bot availability indicator

---

## 💳 Payment System

### Attendee Payments
- **Payment Gateway Integration** — Secure payment processing for event tickets
- **Deep Link Redirects** — `eventapp://` URL scheme for seamless payment callbacks:
  - ✅ Success redirect → Success confirmation page
  - ❌ Failure redirect → Error page with retry option
- **Order-Based Payments** — Payment intents linked to specific booking orders

### Organizer Payouts
- **Multiple Withdrawal Methods**:
  - 💳 **Card Payment** — Withdraw via saved debit/credit cards
  - 📱 **InstaPay** — Egyptian instant payment transfers
  - 📞 **Vodafone Cash** — Mobile wallet withdrawals
- **Saved Cards** — View and manage saved payment cards
- **Withdraw Requests** — Submit payout requests with chosen payment method

---

## 🎟️ Ticketing System

- **Ticket Booking** — Book tickets with quantity selection and optional feature add-ons
- **My Tickets** — View all purchased tickets in a dedicated section
- **E-Ticket Details**:
  - Event name and date
  - Booking code / ID number
  - Seat assignment information
  - Ticket status tracking
  - Selected features list
  - **QR Code** — Unique QR code generated per ticket for entry verification
- **Ticket Info View** — Detailed breakdown before purchase (ticket count, features, event details)

---

## ❤️ Favorites

- **Save Favorite Events** — One-tap love/favorite for any event
- **Favorites List** — Dedicated tab to browse all saved events
- **Auto-Refresh** — Favorites list automatically refreshes when navigating back from event details

---

## ⭐ Reviews & Sentiment Analytics

### Event Reviews
- **Review Cards** — Display individual reviews with user feedback
- **Sortable Reviews** — Sort by different criteria using filter chips
- **Paginated Loading** — Efficiently load reviews with pagination

### Vibe Dashboard (AI-Powered Analytics)
An advanced sentiment analysis dashboard for organizers:

- **Sentiment Summary** — Percentage breakdown chips showing positive, neutral, and negative sentiment
- **Sentiment Breakdown Chart** — Donut chart visualization of sentiment distribution
- **Mood Over Time** — Line chart tracking sentiment trends over configurable time periods:
  - 3 days · 7 days · 14 days · 30 days
- **Negative Alerts** — Flagged negative reviews requiring organizer attention

---

## 👤 User Profile Management

- **View Profile** — Display user information (name, email, city, etc.)
- **Edit Profile** — Update personal information with API synchronization
- **User ID Resolution** — Fetch and manage current user identity
- **Local Caching** — First name and user data cached for fast access

---

## ⚙️ Settings

- **Dark / Light Theme** — Full dark mode support with Material 3 theming
- **Theme Persistence** — Theme preference remembered across sessions
- **Settings Menu** — Clean settings interface with navigation tiles

---

## 🏗️ Admin Panel

- **Organizer Dashboard View** — Grid view of all events with admin controls
- **Event Admin Details** — Detailed admin view for individual events
- **Status Management** — Event status list view with filtering
- **Financial Overview** — Money view for revenue tracking
- **Date Widgets** — Custom date display components

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| **Framework** | Flutter 3.x (Dart 3.x) |
| **State Management** | flutter_bloc (Cubit pattern) + Provider |
| **Navigation** | GoRouter with custom slide transitions |
| **Networking** | Dio + http |
| **Architecture** | Clean Architecture (Data → Manager → Presentation) |
| **Functional Programming** | Dartz (Either pattern for error handling) |
| **Local Storage** | SharedPreferences + FlutterSecureStorage |
| **Theme** | Material 3 with light/dark mode support |
| **Maps** | flutter_map + latlong2 |
| **Calendar** | table_calendar |
| **Media** | image_picker + video_player |
| **Payments** | Custom payment gateway integration |
| **Deep Links** | app_links (eventapp:// scheme) |
| **QR Codes** | qr_flutter |
| **Sharing** | share_plus |
| **SVG Support** | flutter_svg |
| **Icons** | hugeicons + iconsax_flutter + font_awesome_flutter |
| **UI Components** | awesome_dialog, modal_progress_hud, pin_code_fields, dotted_border, introduction_screen |

---

## 📁 Project Structure

```
lib/
├── main.dart                    # App entry point
├── constants.dart               # Global constants (colors, base URL, token)
├── core/
│   ├── errors/                  # Failure models
│   ├── models/                  # Shared models (AuthModel, ResetPasswordModel)
│   ├── utils/                   # API service, router, deep links, storage, styles
│   └── widgets/                 # Reusable widgets (app bar, buttons, error widgets)
├── theme/
│   ├── theme.dart               # Light & dark theme definitions
│   └── theme_controller.dart    # Theme state management
└── features/
    ├── admin/                   # Admin panel (event grid, details, money view)
    ├── authentication/          # Sign in, sign up, OTP, password reset
    ├── chatbot/                 # AI chatbot (repo, models, cubit)
    ├── event/                   # Event creation, editing, assets
    ├── event_dashboard/         # Organizer dashboard & analytics
    ├── event_details/           # Event detail view, media gallery, likes
    ├── event_reviews/           # Reviews list, sentiment analysis, vibe dashboard
    ├── feature/                 # Event features/add-ons CRUD
    ├── home/                    # Home feed, AI search, top trips, hot events
    ├── my_events/               # User's created events
    ├── organizer/               # Organizer payment methods & withdrawals
    ├── payment/                 # Payment processing & deep link callbacks
    ├── search/                  # AI chatbot interface
    ├── settings/                # User profile, edit profile, app settings
    ├── splash/                  # Splash screens & onboarding
    ├── splash_animated/         # Animated splash screen
    └── ticket/                  # Ticket booking, my tickets, e-ticket, favorites
```

Each feature follows the **Clean Architecture** pattern:
```
feature/
├── data/
│   ├── models/         # Data models
│   └── repo/           # Repository interface + implementation
├── manager/
│   └── cubit/          # BLoC Cubits + States
└── presentation/
    ├── views/          # Screen-level widgets
    └── widgets/        # Component-level widgets
```

---

## 🚀 Getting Started

### Prerequisites

- Flutter SDK `>=3.0.0 <4.0.0`
- Dart SDK `>=3.0.0`
- Android Studio / VS Code with Flutter extensions
- An Android or iOS device/emulator

### Installation

```bash
# Clone the repository
git clone https://github.com/mohammed-karam/Event-App.git

# Navigate to the project directory
cd event_app

# Install dependencies
flutter pub get

# Run the app
flutter run
```

### Configuration

The app connects to the TeGy backend API:
```
Base URL: https://tegy.runasp.net/api/v1/
API Docs: http://tegy.runasp.net/swagger/index.html
```

---

## 🎨 Design System

- **Primary Color**: `#0D6EFD` (vibrant blue)
- **Typography**: Poppins, Inter, Mulish, Roboto Condensed, Adamina, Nerko One
- **Material 3**: Full Material You design language
- **Responsive Layout**: `SizeConfig` utility for adaptive sizing across devices
- **Custom Transitions**: Slide-in page transitions throughout the app

---

## 📄 License

This project is private and not published to pub.dev.

---

<p align="center">
  Made with ❤️ using Flutter<br/>
  <strong>Mohamed Karam</strong>
</p>
