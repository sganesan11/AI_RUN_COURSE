# 03-integrations.md

## Integration Contract Skeleton: POS Client to Apollo Gateway (Cart Lookup via Loyalty QR)

### 1. Overview & API Style
* **Source:** Store POS Client (`POS Client`)
* **Target:** Apollo GraphQL Gateway (`Apollo GraphQL Gateway BFF`)
* **API Style:** GraphQL Query over HTTPS (POST `/graphql`)
* **Authentication:** Bearer Token (JWT issued by Auth0 via POS terminal login) plus Store ID header (`X-Meridian-Store-ID`).

---

### 2. Request Payload Shape
```graphql
query FetchCartByLoyaltyQR($qrToken: String!, $storeId: String!) {
  cartByLoyaltyQR(qrToken: $qrToken, storeId: $storeId) {
    cartId
    customerId
    customerName
    items {
      sku
      productName
      quantity
      unitPrice
      storeAvailability {
        storeId
        status
        confidenceBadge
        stalenessTimestamp
      }
    }
    subtotal
    currency
    expiresAt
  }
}
```

---

### 3. Response Payload Shape (Success)
```json
{
  "data": {
    "cartByLoyaltyQR": {
      "cartId": "cart_9982341029",
      "customerId": "cust_8839210",
      "customerName": "Elena Rostova",
      "items": [
        {
          "sku": "MER-SKU-44102",
          "productName": "Meridian Organic Espresso Beans 1kg",
          "quantity": 2,
          "unitPrice": 14.99,
          "storeAvailability": {
            "storeId": "DE-BER-04",
            "status": "AVAILABLE",
            "confidenceBadge": "GREEN",
            "stalenessTimestamp": "2026-12-11T20:30:00Z"
          }
        }
      ],
      "subtotal": 29.98,
      "currency": "EUR",
      "expiresAt": "2026-12-12T08:00:00Z"
    }
  }
}
```

---

### 4. Error Code to User State Mapping (Error / Cache-Miss Handling)

| Error Code / HTTP Status | Internal Root Cause | POS UI User-Facing State & Handling |
|---|---|---|
| **`ERR_QR_EXPIRED` (401)** | Loyalty QR token is older than 5 minutes or invalid. | Display toast: *"QR code expired. Please ask customer to regenerate QR in the Meridian mobile app."* |
| **`ERR_CART_NOT_FOUND` (404)** | Customer has no active online cart or ID mismatch. | Display banner: *"No active online cart found for this customer. Create a new POS cart?"* |
| **`ERR_INVENTORY_CACHE_MISS` (503)** | Redis availability read cache missed, triggering SAP fallback timeout (>800ms). | Display cart with a warning banner: *"Stock status unverified (SAP sync delayed). Verify item presence physically on shelf."* |
| **`ERR_GATEWAY_TIMEOUT` (504)** | Upstream microservice (Cart or Availability) failed to respond within 2000ms SLA. | Display error dialog: *"Network timeout communicating with catalog service. Tap to retry."* |
