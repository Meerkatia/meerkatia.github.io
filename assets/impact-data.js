const impactData = {
  "amount": {
    "old": "price",
    "new": "price - discount",
    "impact": {
      "affected": [
        {
          "column": "col:customer.spend",
          "depth": 1,
          "files": [
            "customer.sql"
          ],
          "kinds": [
            "aggregate"
          ],
          "status": "verified"
        },
        {
          "column": "col:dashboard.sales",
          "depth": 2,
          "files": [
            "dashboard.sql"
          ],
          "kinds": [
            "rename"
          ],
          "status": "verified"
        },
        {
          "column": "col:reporting.value",
          "depth": 2,
          "files": [
            "reporting.sql"
          ],
          "kinds": [
            "rename"
          ],
          "status": "verified"
        },
        {
          "column": "col:revenue.total",
          "depth": 1,
          "files": [
            "revenue.sql"
          ],
          "kinds": [
            "aggregate"
          ],
          "status": "verified"
        }
      ],
      "affected_files": [
        "customer.sql",
        "dashboard.sql",
        "reporting.sql",
        "revenue.sql"
      ],
      "affected_tables": [
        "customer",
        "dashboard",
        "reporting",
        "revenue"
      ],
      "available": true,
      "seeds": [
        {
          "change": "redefined",
          "column": "col:orders.amount",
          "path": "orders.sql",
          "seed": "column_diff"
        }
      ],
      "truncated": false,
      "used_by": []
    },
    "sql": {
      "customer": "CREATE VIEW customer AS\nSELECT customer_id, SUM(amount) AS spend\nFROM orders GROUP BY customer_id;",
      "reporting": "CREATE VIEW reporting AS\nSELECT customer_id AS account, spend AS value\nFROM customer;",
      "dashboard": "CREATE VIEW dashboard AS\nSELECT region AS label, total AS sales\nFROM revenue;",
      "orders": "CREATE VIEW orders AS\nSELECT\n  price - discount AS amount,\n  buyer AS customer_id,\n  market AS region\nFROM raw_orders;",
      "revenue": "CREATE VIEW revenue AS\nSELECT region, SUM(amount) AS total\nFROM orders GROUP BY region;"
    },
    "before": {
      "customer": [
        [
          "Ada",
          120
        ],
        [
          "Ben",
          80
        ],
        [
          "Kim",
          50
        ]
      ],
      "reporting": [
        [
          "Ada",
          120
        ],
        [
          "Ben",
          80
        ],
        [
          "Kim",
          50
        ]
      ],
      "dashboard": [
        [
          "AU",
          120
        ],
        [
          "JP",
          50
        ],
        [
          "KR",
          80
        ]
      ],
      "orders": [
        [
          120,
          "Ada",
          "AU"
        ],
        [
          80,
          "Ben",
          "KR"
        ],
        [
          50,
          "Kim",
          "JP"
        ]
      ],
      "revenue": [
        [
          "AU",
          120
        ],
        [
          "JP",
          50
        ],
        [
          "KR",
          80
        ]
      ]
    },
    "after": {
      "customer": [
        [
          "Ada",
          100
        ],
        [
          "Ben",
          75
        ],
        [
          "Kim",
          50
        ]
      ],
      "reporting": [
        [
          "Ada",
          100
        ],
        [
          "Ben",
          75
        ],
        [
          "Kim",
          50
        ]
      ],
      "dashboard": [
        [
          "AU",
          100
        ],
        [
          "JP",
          50
        ],
        [
          "KR",
          75
        ]
      ],
      "orders": [
        [
          100,
          "Ada",
          "AU"
        ],
        [
          75,
          "Ben",
          "KR"
        ],
        [
          50,
          "Kim",
          "JP"
        ]
      ],
      "revenue": [
        [
          "AU",
          100
        ],
        [
          "JP",
          50
        ],
        [
          "KR",
          75
        ]
      ]
    }
  },
  "customer_id": {
    "old": "buyer",
    "new": "UPPER(buyer)",
    "impact": {
      "affected": [
        {
          "column": "col:customer.customer_id",
          "depth": 1,
          "files": [
            "customer.sql"
          ],
          "kinds": [
            "direct"
          ],
          "status": "verified"
        },
        {
          "column": "col:reporting.account",
          "depth": 2,
          "files": [
            "reporting.sql"
          ],
          "kinds": [
            "rename"
          ],
          "status": "verified"
        }
      ],
      "affected_files": [
        "customer.sql",
        "reporting.sql"
      ],
      "affected_tables": [
        "customer",
        "reporting"
      ],
      "available": true,
      "seeds": [
        {
          "change": "redefined",
          "column": "col:orders.customer_id",
          "path": "orders.sql",
          "seed": "column_diff"
        }
      ],
      "truncated": false,
      "used_by": [
        {
          "files": [
            "customer.sql"
          ],
          "kinds": [
            "group_key"
          ],
          "status": "verified",
          "table": "table:customer"
        }
      ]
    },
    "sql": {
      "customer": "CREATE VIEW customer AS\nSELECT customer_id, SUM(amount) AS spend\nFROM orders GROUP BY customer_id;",
      "reporting": "CREATE VIEW reporting AS\nSELECT customer_id AS account, spend AS value\nFROM customer;",
      "dashboard": "CREATE VIEW dashboard AS\nSELECT region AS label, total AS sales\nFROM revenue;",
      "orders": "CREATE VIEW orders AS\nSELECT\n  price AS amount,\n  UPPER(buyer) AS customer_id,\n  market AS region\nFROM raw_orders;",
      "revenue": "CREATE VIEW revenue AS\nSELECT region, SUM(amount) AS total\nFROM orders GROUP BY region;"
    },
    "before": {
      "customer": [
        [
          "Ada",
          120
        ],
        [
          "Ben",
          80
        ],
        [
          "Kim",
          50
        ]
      ],
      "reporting": [
        [
          "Ada",
          120
        ],
        [
          "Ben",
          80
        ],
        [
          "Kim",
          50
        ]
      ],
      "dashboard": [
        [
          "AU",
          120
        ],
        [
          "JP",
          50
        ],
        [
          "KR",
          80
        ]
      ],
      "orders": [
        [
          120,
          "Ada",
          "AU"
        ],
        [
          80,
          "Ben",
          "KR"
        ],
        [
          50,
          "Kim",
          "JP"
        ]
      ],
      "revenue": [
        [
          "AU",
          120
        ],
        [
          "JP",
          50
        ],
        [
          "KR",
          80
        ]
      ]
    },
    "after": {
      "customer": [
        [
          "ADA",
          120
        ],
        [
          "BEN",
          80
        ],
        [
          "KIM",
          50
        ]
      ],
      "reporting": [
        [
          "ADA",
          120
        ],
        [
          "BEN",
          80
        ],
        [
          "KIM",
          50
        ]
      ],
      "dashboard": [
        [
          "AU",
          120
        ],
        [
          "JP",
          50
        ],
        [
          "KR",
          80
        ]
      ],
      "orders": [
        [
          120,
          "ADA",
          "AU"
        ],
        [
          80,
          "BEN",
          "KR"
        ],
        [
          50,
          "KIM",
          "JP"
        ]
      ],
      "revenue": [
        [
          "AU",
          120
        ],
        [
          "JP",
          50
        ],
        [
          "KR",
          80
        ]
      ]
    }
  },
  "region": {
    "old": "market",
    "new": "LOWER(market)",
    "impact": {
      "affected": [
        {
          "column": "col:dashboard.label",
          "depth": 2,
          "files": [
            "dashboard.sql"
          ],
          "kinds": [
            "rename"
          ],
          "status": "verified"
        },
        {
          "column": "col:revenue.region",
          "depth": 1,
          "files": [
            "revenue.sql"
          ],
          "kinds": [
            "direct"
          ],
          "status": "verified"
        }
      ],
      "affected_files": [
        "dashboard.sql",
        "revenue.sql"
      ],
      "affected_tables": [
        "dashboard",
        "revenue"
      ],
      "available": true,
      "seeds": [
        {
          "change": "redefined",
          "column": "col:orders.region",
          "path": "orders.sql",
          "seed": "column_diff"
        }
      ],
      "truncated": false,
      "used_by": [
        {
          "files": [
            "revenue.sql"
          ],
          "kinds": [
            "group_key"
          ],
          "status": "verified",
          "table": "table:revenue"
        }
      ]
    },
    "sql": {
      "customer": "CREATE VIEW customer AS\nSELECT customer_id, SUM(amount) AS spend\nFROM orders GROUP BY customer_id;",
      "reporting": "CREATE VIEW reporting AS\nSELECT customer_id AS account, spend AS value\nFROM customer;",
      "dashboard": "CREATE VIEW dashboard AS\nSELECT region AS label, total AS sales\nFROM revenue;",
      "orders": "CREATE VIEW orders AS\nSELECT\n  price AS amount,\n  buyer AS customer_id,\n  LOWER(market) AS region\nFROM raw_orders;",
      "revenue": "CREATE VIEW revenue AS\nSELECT region, SUM(amount) AS total\nFROM orders GROUP BY region;"
    },
    "before": {
      "customer": [
        [
          "Ada",
          120
        ],
        [
          "Ben",
          80
        ],
        [
          "Kim",
          50
        ]
      ],
      "reporting": [
        [
          "Ada",
          120
        ],
        [
          "Ben",
          80
        ],
        [
          "Kim",
          50
        ]
      ],
      "dashboard": [
        [
          "AU",
          120
        ],
        [
          "JP",
          50
        ],
        [
          "KR",
          80
        ]
      ],
      "orders": [
        [
          120,
          "Ada",
          "AU"
        ],
        [
          80,
          "Ben",
          "KR"
        ],
        [
          50,
          "Kim",
          "JP"
        ]
      ],
      "revenue": [
        [
          "AU",
          120
        ],
        [
          "JP",
          50
        ],
        [
          "KR",
          80
        ]
      ]
    },
    "after": {
      "customer": [
        [
          "Ada",
          120
        ],
        [
          "Ben",
          80
        ],
        [
          "Kim",
          50
        ]
      ],
      "reporting": [
        [
          "Ada",
          120
        ],
        [
          "Ben",
          80
        ],
        [
          "Kim",
          50
        ]
      ],
      "dashboard": [
        [
          "au",
          120
        ],
        [
          "jp",
          50
        ],
        [
          "kr",
          80
        ]
      ],
      "orders": [
        [
          120,
          "Ada",
          "au"
        ],
        [
          80,
          "Ben",
          "kr"
        ],
        [
          50,
          "Kim",
          "jp"
        ]
      ],
      "revenue": [
        [
          "au",
          120
        ],
        [
          "jp",
          50
        ],
        [
          "kr",
          80
        ]
      ]
    }
  }
};
