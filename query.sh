#!/usr/bin/env bash
set -eux
HOST="http://127.0.0.1:8080"

echo "by sending OPTIONS we get avalible methods"
curl -s -i -X OPTIONS "$HOST/contacts"
echo -e "\n"

echo "sending params in URI not in body"
curl -s -i "$HOST/feed?q=foo&limit=10&sort=-published"
echo -e "\n"

echo "sending params in body and un caching"
curl -s -i -X POST "$HOST/feed" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  --data "q=foo&limit=10&sort=-published"
echo -e "\n"

echo "sending params in body safe and cachable"
curl -s -i -X QUERY "$HOST/feed" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  --data "q=foo&limit=10&sort=-published"
echo -e "\n"

echo "sending sophisticated JSONPath body"
curl -s -i -X QUERY "$HOST/errata.json" \
  -H "Content-Type: application/jsonpath" \
  --data '$..[?@.status=="Rejected" && @.submit_date>"2024"]["doc-id"]'
