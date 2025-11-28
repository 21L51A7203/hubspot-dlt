# HubSpot API Documentation

This integration uses the HubSpot CRM v3 Deals API.

Base URL:
https://api.hubapi.com/crm/v3/objects/deals

### Authorization
Authentication is done using a Private App Token:

Header:
Authorization: Bearer <private_app_token>

### Fields Fetched
- dealname
- amount
- dealstage
- createdate

### Pagination
HubSpot uses cursor-based pagination.

The API returns:
{
  "paging": {
    "next": {
      "after": "cursor_value"
    }
  }
}
