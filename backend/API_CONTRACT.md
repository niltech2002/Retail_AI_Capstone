# Retail AI Backend Contract

The current Streamlit frontend is a static shell. It does not make live API calls yet, so the backend below is designed to match the existing user journeys and to be drop-in compatible when the frontend is wired up later.

## Frontend analysis

- Home page: hero, platform metrics, feature cards, footer. No backend call today.
- Product Recommendation page: search field, category, minimum rating, price range, recommendation button, and a three-card recommendation section.
- Product Comparison page: two product selectors, compare action, side-by-side product cards, and a comparison table.
- Ask AI page: chat-style prompt input, conversation area, and suggested question shortcuts.
- Customer Insights page: KPIs plus monthly sales and category performance charts.
- Team/About pages: static content only.
- Auth flow: none in the current frontend.

## Backend endpoints

### `GET /health`
Basic service health check.

Response:
```json
{"status": "ok", "service": "Retail AI Backend"}
```

### `GET /api/v1/products`
Search and filter the catalog.

Query params:
- `query` string
- `category` string
- `min_rating` number
- `min_price` number
- `max_price` number
- `limit` integer
- `offset` integer

Response body:
```json
{
  "products": [
    {
      "id": "prd-iphone-15",
      "name": "iPhone 15",
      "category": "Electronics",
      "brand": "Apple",
      "price": 79999,
      "rating": 4.8,
      "review_count": 12450,
      "availability": "In Stock",
      "image_url": "https://placehold.co/600x400",
      "description": "...",
      "features": ["A16 Bionic"],
      "tags": ["smartphone"],
      "popularity": 98,
      "is_active": true,
      "created_at": "2026-07-29T00:00:00Z",
      "updated_at": "2026-07-29T00:00:00Z"
    }
  ],
  "total": 1,
  "limit": 20,
  "offset": 0,
  "filters": {
    "query": null,
    "category": null,
    "min_rating": null,
    "min_price": null,
    "max_price": null
  }
}
```

### `GET /api/v1/products/{product_id}`
Fetch a single product.

Response body: product object.

### `GET /api/v1/products/meta/categories`
Return categories for filter dropdowns.

Response:
```json
{"categories": ["Beauty", "Electronics", "Home & Kitchen", "Sports"]}
```

### `POST /api/v1/recommendations`
Mocked AI recommendation engine.

Request body:
```json
{
  "query": "gaming laptop under 80000",
  "category": "Electronics",
  "min_rating": 4,
  "min_price": 1000,
  "max_price": 80000,
  "limit": 3
}
```

Response body:
```json
{
  "query": "gaming laptop under 80000",
  "summary": "...",
  "applied_filters": {"category": "Electronics"},
  "recommendations": [
    {
      "product": {"id": "prd-gaming-laptop", "name": "Apex Gaming Laptop", "...": "..."},
      "score": 123.4,
      "reason": "...",
      "matched_attributes": ["name", "tag"]
    }
  ]
}
```

### `POST /api/v1/comparisons`
Compare two catalog items.

Request body:
```json
{"product_1_id": "prd-iphone-15", "product_2_id": "prd-budget-smartphone"}
```

Response body:
```json
{
  "product_1": {...},
  "product_2": {...},
  "winner": "prd-iphone-15",
  "summary": "...",
  "feature_rows": [
    {"feature": "Price", "product_1_value": "₹79,999", "product_2_value": "₹24,999", "winner": "prd-budget-smartphone"}
  ]
}
```

### `POST /api/v1/chat`
Mock AI chat assistant.

Request body:
```json
{
  "session_id": null,
  "message": "Suggest me the best gaming laptop under ₹80,000.",
  "history": []
}
```

Response body:
```json
{
  "session_id": "...",
  "reply": "...",
  "suggested_products": [{"id": "prd-gaming-laptop", "...": "..."}],
  "sources": ["Apex Gaming Laptop"],
  "follow_up_questions": ["Do you want a budget-friendly alternative?"],
  "created_at": "2026-07-29T00:00:00Z"
}
```

### `GET /api/v1/insights`
Returns the metrics and chart data used by the Customer Insights page.

Response body:
```json
{
  "generated_at": "2026-07-29T00:00:00Z",
  "overview": [
    {"label": "Products", "value": "8+"},
    {"label": "Customers", "value": "11K+"}
  ],
  "monthly_sales": [{"label": "Jan", "value": 120}],
  "category_performance": [{"label": "Electronics", "value": 92.3}],
  "top_products": [{"id": "prd-iphone-15", "name": "iPhone 15"}],
  "customer_segments": [{"segment": "Returning Buyers", "share": 41}]
}
```

## Authentication

- No authentication flow exists in the current frontend.
- The backend is intentionally anonymous for now so the Streamlit UI can call it without extra credentials.
- A token-based auth layer can be added later without changing the data contracts.

## Database entities

- `products`: catalog source for search, recommendations, comparison, and chat suggestions.
- `chat_sessions`: chat session container for the assistant.
- `chat_messages`: persisted conversation messages.
- `insight_snapshots`: cached/generated analytics payloads.
