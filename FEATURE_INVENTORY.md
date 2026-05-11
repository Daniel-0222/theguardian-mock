# Feature Inventory - The Guardian Mock

## Required Features (Must Have)

### F1: Homepage
- [x] Hero/lead story with large image
- [x] Headlines section with multiple stories
- [x] Section blocks (News, Sport, Opinion, Culture, Lifestyle)
- [x] Most Viewed sidebar
- [x] Navigation bar with all sections
- [x] Footer

### F2: Navigation
- [x] Top navigation bar with section links
- [x] Sub-navigation within sections
- [x] Logo links to homepage
- [x] Search icon opens search
- [x] Mobile-responsive hamburger menu consideration

### F3: Article Pages
- [x] Headline, standfirst, byline
- [x] Author name, avatar, date
- [x] Article body with paragraphs and images
- [x] Share buttons
- [x] Topic tags
- [x] Related articles
- [x] Comment section

### F4: Section Pages
- [x] Section header with name
- [x] Lead/featured story
- [x] Story grid/list
- [x] Sub-section navigation
- [x] Pagination (Show more)

### F5: Search
- [x] Search input in header
- [x] Search results page
- [x] Result cards with title, snippet, date
- [x] Filter by section
- [x] Pagination of results

### F6: Comment System
- [x] View comments on articles
- [x] Post a comment (logged-in simulation)
- [x] Reply to comments
- [x] Comment count display

### F7: Author Pages
- [x] Author profile with bio
- [x] List of articles by author

### F8: Topic/Tag Pages
- [x] Topic page listing articles with that tag
- [x] Tag links from article pages

### F9: Most Viewed
- [x] Most viewed articles list
- [x] Clickable links to articles

### F10: Live Blog
- [x] Timestamped updates
- [x] Key events summary
- [x] Blog-specific layout

## Nice-to-Have Features

### F11: Weather Widget
- [ ] Basic weather display on homepage

### F12: Edition Selector
- [ ] UK/US/Australia toggle

### F13: Newsletter Signup
- [ ] Email subscription form

## Env-Support Routes (Hidden)

### E1: State Reset
- POST /env/reset - Reset all state to initial

### E2: State Snapshot  
- GET /env/state - Return current state as JSON

### E3: Article Management
- POST /env/articles - Create article
- DELETE /env/articles/<id> - Delete article

### E4: Comment Management
- POST /env/comments - Create comment
- DELETE /env/comments/<id> - Delete comment
