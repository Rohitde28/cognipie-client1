# Platform Migration Comparison: Original Source vs. New Frontend UI

This table outlines the features and pages present in the original React application (`calidesi-source`) compared to the new premium HTML/CSS UI framework we are building.

> [!NOTE]
> We have successfully ported the Core Landing and Authentication modules. The next phase will involve generating the missing dashboard and internal application views using our new design system.

## 📊 Feature Comparison Table

| Feature / Page | Original Source (`calidesi-source`) | New Frontend UI Status | Notes |
| :--- | :--- | :--- | :--- |
| **Home / Landing** | `home.tsx` | ✅ **Completed** (`index.html`) | Full SPA with dynamic filters, categories, sleek loaders, and responsive grid. |
| **Authentication Flow** | `auth-magic.tsx`<br>`auth-reset-password.tsx` | ✅ **Completed** (`login.html`, `signup.html`, `forgot-password.html`) | Upgraded to a multi-page flow with enterprise form validation and proper grid layout. |
| **Publish Listing** | `create-listing.tsx` | ❌ **Missing** | Needs a dedicated `create-listing.html` admin dashboard for Enterprises to post jobs. |
| **Listing Details** | `listing-detail.tsx` | ❌ **Missing** | Needs a dedicated `job-detail.html` page to show full descriptions, company info, and an "Apply Now" form. |
| **Direct Messaging** | `messages.tsx` | ❌ **Missing** | Needs a `messages.html` inbox UI for Candidates and Enterprises to chat. |
| **Private Profile** | `profile.tsx` | ❌ **Missing** | Needs a `dashboard.html` for users to manage their resumes, saved jobs, and account settings. |
| **Public Profile** | `public-profile.tsx` | ❌ **Missing** | Needs an `enterprise-profile.html` page to display an employer's details and active listings. |
| **Advanced Search** | `search.tsx` | ⚠️ **Partial** | We have frontend filtering on `index.html`, but we need a dedicated `search.html` for deep queries and pagination. |

---

## 🚀 Next Steps

To make this site 100% production-ready and achieve feature parity with the original source, we should immediately build the missing internal pages. 

**Which of the missing UI pages would you like me to generate next?**
1. 📝 `job-detail.html` (The page a user sees when they click on a listing)
2. 🏢 `create-listing.html` (The dashboard for enterprises to post a job)
3. 👤 `dashboard.html` (The user profile / settings area)
4. 💬 `messages.html` (The internal chat inbox)
