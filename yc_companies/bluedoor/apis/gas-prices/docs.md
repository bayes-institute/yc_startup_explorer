# Gas Prices API Docs | bluedoor

**URL:** https://bluedoor.sh/apis/gas-prices/docs
**Description:** Documentation for Gas Prices API.

---

## Gas Prices API docs.

Public gas-station, fuel-price, chain-coverage, and source-lineage data across 16 US retailer chains, 50 states, and 12 fuel grades, with posted, cash, and credit prices.

### Base URL

https://api.bluedoor.sh/gas-prices/v1

### Authentication

Server-issued API keys stay outside browser code.

### Contract

### Quick request

curl https://api.bluedoor.sh/gas-prices/v1/stats \
  -H "Authorization: Bearer $BLUEDOOR_API_KEY"
