
(function () {
  "use strict";

  const DEMO_TODAY = "2026-05-24";
  const DEMO_TODAY_TIME = "2026-05-24T12:00:00Z";
  const BANK_DEMO_DATA = {
  "account_registry": {
    "410201": {
      "account_category": "Retail Deposit",
      "account_id": 410201,
      "account_label": "Alice Everyday Banking",
      "account_number_masked": "******0201",
      "branch_code": "TLV01",
      "currency": "ILS",
      "line_of_business": "Consumer Banking",
      "opened_date": "2019-02-14",
      "ownership_model": "SINGLE",
      "primary_customer_id": 200000008,
      "product_types": [
        "checking",
        "savings"
      ],
      "relationship_group": "PERSONAL_ALICE",
      "status": "Active"
    },
    "410202": {
      "account_category": "Retail Deposit",
      "account_id": 410202,
      "account_label": "Ben Salary Checking",
      "account_number_masked": "******0202",
      "branch_code": "HFA01",
      "currency": "ILS",
      "line_of_business": "Consumer Banking",
      "opened_date": "2017-09-08",
      "ownership_model": "SINGLE",
      "primary_customer_id": 200000016,
      "product_types": [
        "checking",
        "credit_card"
      ],
      "relationship_group": "PERSONAL_BEN",
      "status": "Active"
    },
    "410203": {
      "account_category": "Brokerage",
      "account_id": 410203,
      "account_label": "Ben Growth Investments",
      "account_number_masked": "******0203",
      "branch_code": "HFA03",
      "currency": "ILS",
      "line_of_business": "Wealth Management",
      "opened_date": "2020-04-21",
      "ownership_model": "SINGLE",
      "primary_customer_id": 200000016,
      "product_types": [
        "investments"
      ],
      "relationship_group": "PERSONAL_BEN",
      "status": "Active"
    },
    "410204": {
      "account_category": "Mortgage",
      "account_id": 410204,
      "account_label": "Carla and David Home Loan",
      "account_number_masked": "******0204",
      "branch_code": "JRS02",
      "currency": "ILS",
      "line_of_business": "Lending",
      "opened_date": "2022-08-01",
      "ownership_model": "JOINT",
      "primary_customer_id": 200000024,
      "product_types": [
        "mortgage"
      ],
      "relationship_group": "SHARED_HOME_LOAN_CD",
      "status": "Active"
    },
    "410205": {
      "account_category": "Retail Deposit",
      "account_id": 410205,
      "account_label": "David and Emma Household Checking",
      "account_number_masked": "******0205",
      "branch_code": "RMG01",
      "currency": "ILS",
      "line_of_business": "Consumer Banking",
      "opened_date": "2018-07-18",
      "ownership_model": "JOINT",
      "primary_customer_id": 200000032,
      "product_types": [
        "checking"
      ],
      "relationship_group": "JOINT_HOUSEHOLD_DE",
      "status": "Active"
    },
    "410206": {
      "account_category": "Brokerage",
      "account_id": 410206,
      "account_label": "David and Emma Joint Investments",
      "account_number_masked": "******0206",
      "branch_code": "RMG09",
      "currency": "ILS",
      "line_of_business": "Wealth Management",
      "opened_date": "2019-05-09",
      "ownership_model": "JOINT",
      "primary_customer_id": 200000032,
      "product_types": [
        "investments"
      ],
      "relationship_group": "JOINT_HOUSEHOLD_DE",
      "status": "Active"
    },
    "410207": {
      "account_category": "Multi-Currency",
      "account_id": 410207,
      "account_label": "David and Emma FX Wallet",
      "account_number_masked": "******0207",
      "branch_code": "RMG11",
      "currency": "ILS",
      "line_of_business": "Global Banking",
      "opened_date": "2021-01-11",
      "ownership_model": "JOINT",
      "primary_customer_id": 200000032,
      "product_types": [
        "foreign_currency"
      ],
      "relationship_group": "JOINT_HOUSEHOLD_DE",
      "status": "Active"
    },
    "410208": {
      "account_category": "Savings",
      "account_id": 410208,
      "account_label": "David Reserve Savings",
      "account_number_masked": "******0208",
      "branch_code": "RMG01",
      "currency": "ILS",
      "line_of_business": "Consumer Banking",
      "opened_date": "2023-02-02",
      "ownership_model": "SINGLE",
      "primary_customer_id": 200000032,
      "product_types": [
        "savings"
      ],
      "relationship_group": "PERSONAL_DAVID",
      "status": "Active"
    },
    "410209": {
      "account_category": "Credit Card",
      "account_id": 410209,
      "account_label": "Emma Platinum Card",
      "account_number_masked": "******0209",
      "branch_code": "RMG05",
      "currency": "ILS",
      "line_of_business": "Cards",
      "opened_date": "2022-10-27",
      "ownership_model": "SINGLE",
      "primary_customer_id": 200000040,
      "product_types": [
        "credit_card"
      ],
      "relationship_group": "PERSONAL_EMMA",
      "status": "Active"
    },
    "410210": {
      "account_category": "Retail Deposit",
      "account_id": 410210,
      "account_label": "Yosi Personal Banking",
      "account_number_masked": "******0210",
      "branch_code": "TLV07",
      "currency": "ILS",
      "line_of_business": "Consumer Banking",
      "opened_date": "2024-09-01",
      "ownership_model": "SINGLE",
      "primary_customer_id": 36255388,
      "product_types": [
        "checking",
        "savings"
      ],
      "relationship_group": "PERSONAL_YOSI",
      "status": "Active"
    }
  },
  "associated_accounts": {
    "REL1001": {
      "access_level": "FULL",
      "account_id": 410201,
      "account_nickname": "Alice Main",
      "customer_id": 200000008,
      "linked_since": "2019-02-14",
      "online_banking_entitled": true,
      "ownership_percentage": 100,
      "ownership_type": "INDIVIDUAL",
      "relationship_id": "REL1001",
      "relationship_status": "ACTIVE",
      "role": "PRIMARY_OWNER",
      "statement_delivery": "eStatement"
    },
    "REL1002": {
      "access_level": "FULL",
      "account_id": 410202,
      "account_nickname": "Salary",
      "customer_id": 200000016,
      "linked_since": "2017-09-08",
      "online_banking_entitled": true,
      "ownership_percentage": 100,
      "ownership_type": "INDIVIDUAL",
      "relationship_id": "REL1002",
      "relationship_status": "ACTIVE",
      "role": "PRIMARY_OWNER",
      "statement_delivery": "eStatement"
    },
    "REL1003": {
      "access_level": "TRADE_AND_VIEW",
      "account_id": 410203,
      "account_nickname": "Growth Portfolio",
      "customer_id": 200000016,
      "linked_since": "2020-04-21",
      "online_banking_entitled": true,
      "ownership_percentage": 100,
      "ownership_type": "INDIVIDUAL",
      "relationship_id": "REL1003",
      "relationship_status": "ACTIVE",
      "role": "PRIMARY_OWNER",
      "statement_delivery": "eStatement"
    },
    "REL1004": {
      "access_level": "VIEW_AND_PAY",
      "account_id": 410204,
      "account_nickname": "Home Loan",
      "customer_id": 200000024,
      "linked_since": "2022-08-01",
      "online_banking_entitled": true,
      "ownership_percentage": 50,
      "ownership_type": "JOINT",
      "relationship_id": "REL1004",
      "relationship_status": "ACTIVE",
      "role": "PRIMARY_BORROWER",
      "statement_delivery": "eStatement"
    },
    "REL1005": {
      "access_level": "VIEW_AND_PAY",
      "account_id": 410204,
      "account_nickname": "Shared Mortgage",
      "customer_id": 200000032,
      "linked_since": "2022-08-01",
      "online_banking_entitled": true,
      "ownership_percentage": 50,
      "ownership_type": "JOINT",
      "relationship_id": "REL1005",
      "relationship_status": "ACTIVE",
      "role": "CO_BORROWER",
      "statement_delivery": "eStatement"
    },
    "REL1006": {
      "access_level": "FULL",
      "account_id": 410205,
      "account_nickname": "Household",
      "customer_id": 200000032,
      "linked_since": "2018-07-18",
      "online_banking_entitled": true,
      "ownership_percentage": 50,
      "ownership_type": "JOINT",
      "relationship_id": "REL1006",
      "relationship_status": "ACTIVE",
      "role": "PRIMARY_OWNER",
      "statement_delivery": "eStatement"
    },
    "REL1007": {
      "access_level": "FULL",
      "account_id": 410205,
      "account_nickname": "Household",
      "customer_id": 200000040,
      "linked_since": "2018-07-18",
      "online_banking_entitled": true,
      "ownership_percentage": 50,
      "ownership_type": "JOINT",
      "relationship_id": "REL1007",
      "relationship_status": "ACTIVE",
      "role": "JOINT_OWNER",
      "statement_delivery": "eStatement"
    },
    "REL1008": {
      "access_level": "TRADE_AND_VIEW",
      "account_id": 410206,
      "account_nickname": "Joint Portfolio",
      "customer_id": 200000032,
      "linked_since": "2019-05-09",
      "online_banking_entitled": true,
      "ownership_percentage": 50,
      "ownership_type": "JOINT",
      "relationship_id": "REL1008",
      "relationship_status": "ACTIVE",
      "role": "PRIMARY_OWNER",
      "statement_delivery": "eStatement"
    },
    "REL1009": {
      "access_level": "TRADE_AND_VIEW",
      "account_id": 410206,
      "account_nickname": "Joint Portfolio",
      "customer_id": 200000040,
      "linked_since": "2019-05-09",
      "online_banking_entitled": true,
      "ownership_percentage": 50,
      "ownership_type": "JOINT",
      "relationship_id": "REL1009",
      "relationship_status": "ACTIVE",
      "role": "JOINT_OWNER",
      "statement_delivery": "eStatement"
    },
    "REL1010": {
      "access_level": "FULL",
      "account_id": 410207,
      "account_nickname": "FX Wallet",
      "customer_id": 200000032,
      "linked_since": "2021-01-11",
      "online_banking_entitled": true,
      "ownership_percentage": 50,
      "ownership_type": "JOINT",
      "relationship_id": "REL1010",
      "relationship_status": "ACTIVE",
      "role": "PRIMARY_OWNER",
      "statement_delivery": "eStatement"
    },
    "REL1011": {
      "access_level": "FULL",
      "account_id": 410207,
      "account_nickname": "FX Wallet",
      "customer_id": 200000040,
      "linked_since": "2021-01-11",
      "online_banking_entitled": true,
      "ownership_percentage": 50,
      "ownership_type": "JOINT",
      "relationship_id": "REL1011",
      "relationship_status": "ACTIVE",
      "role": "JOINT_OWNER",
      "statement_delivery": "eStatement"
    },
    "REL1012": {
      "access_level": "FULL",
      "account_id": 410208,
      "account_nickname": "Reserve Savings",
      "customer_id": 200000032,
      "linked_since": "2023-02-02",
      "online_banking_entitled": true,
      "ownership_percentage": 100,
      "ownership_type": "INDIVIDUAL",
      "relationship_id": "REL1012",
      "relationship_status": "ACTIVE",
      "role": "PRIMARY_OWNER",
      "statement_delivery": "eStatement"
    },
    "REL1013": {
      "access_level": "FULL",
      "account_id": 410209,
      "account_nickname": "Travel Rewards",
      "customer_id": 200000040,
      "linked_since": "2022-10-27",
      "online_banking_entitled": true,
      "ownership_percentage": 100,
      "ownership_type": "INDIVIDUAL",
      "relationship_id": "REL1013",
      "relationship_status": "ACTIVE",
      "role": "PRIMARY_OWNER",
      "statement_delivery": "eStatement"
    },
    "REL1014": {
      "access_level": "FULL",
      "account_id": 410210,
      "account_nickname": "Main",
      "customer_id": 36255388,
      "linked_since": "2024-09-01",
      "online_banking_entitled": true,
      "ownership_percentage": 100,
      "ownership_type": "INDIVIDUAL",
      "relationship_id": "REL1014",
      "relationship_status": "ACTIVE",
      "role": "PRIMARY_OWNER",
      "statement_delivery": "eStatement"
    }
  },
  "checking_accounts": {
    "410201": {
      "account_id": 410201,
      "available_balance": 28120.72,
      "current_balance": 28450.72,
      "debit_card_last4": "2201",
      "direct_deposit_enabled": true,
      "iban": "IL620108000000410201",
      "last_statement_date": "2026-05-15",
      "ledger_balance": 28450.72,
      "monthly_fee": 0,
      "next_statement_date": "2026-06-15",
      "overdraft_limit": 2500,
      "product_id": "CHK-410201",
      "routing_number": "0108001201"
    },
    "410202": {
      "account_id": 410202,
      "available_balance": 19240.14,
      "current_balance": 19680.14,
      "debit_card_last4": "2202",
      "direct_deposit_enabled": true,
      "iban": "IL620108000000410202",
      "last_statement_date": "2026-05-12",
      "ledger_balance": 19680.14,
      "monthly_fee": 12,
      "next_statement_date": "2026-06-12",
      "overdraft_limit": 4000,
      "product_id": "CHK-410202",
      "routing_number": "0108001202"
    },
    "410205": {
      "account_id": 410205,
      "available_balance": 44820.33,
      "current_balance": 45210.33,
      "debit_card_last4": "2205",
      "direct_deposit_enabled": true,
      "iban": "IL620108000000410205",
      "last_statement_date": "2026-05-08",
      "ledger_balance": 45210.33,
      "monthly_fee": 0,
      "next_statement_date": "2026-06-08",
      "overdraft_limit": 6000,
      "product_id": "CHK-410205",
      "routing_number": "0108001205"
    },
    "410210": {
      "account_id": 410210,
      "available_balance": 32940.48,
      "current_balance": 33210.48,
      "debit_card_last4": "2210",
      "direct_deposit_enabled": true,
      "iban": "IL620108000000410210",
      "last_statement_date": "2026-05-16",
      "ledger_balance": 33210.48,
      "monthly_fee": 0,
      "next_statement_date": "2026-06-16",
      "overdraft_limit": 3000,
      "product_id": "CHK-410210",
      "routing_number": "0108001210"
    }
  },
  "checking_transactions": {
    "410201-1": {
      "account_id": 410201,
      "amount": 12400,
      "balance_after": 27840,
      "booked_at": "2026-05-24T08:00:00Z",
      "channel": "ACH",
      "counterparty_name": "Employer",
      "currency": "ILS",
      "description": "Salary deposit",
      "direction": "credit",
      "reference": "CHKREF4102011001",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410201-1001",
      "transaction_sequence": 1001,
      "transaction_type": "salary_credit",
      "value_date": "2026-05-24"
    },
    "410201-10": {
      "account_id": 410201,
      "amount": 2007.5,
      "balance_after": 28434.9,
      "booked_at": "2026-05-15T08:03:00Z",
      "channel": "FASTER_PAYMENTS",
      "counterparty_name": "Internal transfer",
      "currency": "ILS",
      "description": "Incoming bank transfer",
      "direction": "credit",
      "reference": "CHKREF4102011010",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410201-1010",
      "transaction_sequence": 1010,
      "transaction_type": "incoming_transfer",
      "value_date": "2026-05-15"
    },
    "410201-11": {
      "account_id": 410201,
      "amount": 12625,
      "balance_after": 29192.5,
      "booked_at": "2026-05-14T09:10:00Z",
      "channel": "ACH",
      "counterparty_name": "Employer",
      "currency": "ILS",
      "description": "Salary deposit",
      "direction": "credit",
      "reference": "CHKREF4102011011",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410201-1011",
      "transaction_sequence": 1011,
      "transaction_type": "salary_credit",
      "value_date": "2026-05-14"
    },
    "410201-12": {
      "account_id": 410201,
      "amount": 333.15,
      "balance_after": 27309.8,
      "booked_at": "2026-05-13T10:17:00Z",
      "channel": "CARD",
      "counterparty_name": "Shufersal",
      "currency": "ILS",
      "description": "Supermarket purchase",
      "direction": "debit",
      "reference": "CHKREF4102011012",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410201-1012",
      "transaction_sequence": 1012,
      "transaction_type": "point_of_sale",
      "value_date": "2026-05-13"
    },
    "410201-13": {
      "account_id": 410201,
      "amount": 449.3,
      "balance_after": 27172.8,
      "booked_at": "2026-05-12T11:24:00Z",
      "channel": "ACH",
      "counterparty_name": "IEC",
      "currency": "ILS",
      "description": "Electric utility payment",
      "direction": "debit",
      "reference": "CHKREF4102011013",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410201-1013",
      "transaction_sequence": 1013,
      "transaction_type": "utility_direct_debit",
      "value_date": "2026-05-12"
    },
    "410201-14": {
      "account_id": 410201,
      "amount": 445,
      "balance_after": 27307,
      "booked_at": "2026-05-11T12:31:00Z",
      "channel": "ATM",
      "counterparty_name": "Bank ATM",
      "currency": "ILS",
      "description": "ATM cash withdrawal",
      "direction": "debit",
      "reference": "CHKREF4102011014",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410201-1014",
      "transaction_sequence": 1014,
      "transaction_type": "atm_withdrawal",
      "value_date": "2026-05-11"
    },
    "410201-15": {
      "account_id": 410201,
      "amount": 2095,
      "balance_after": 28765.4,
      "booked_at": "2026-05-10T13:38:00Z",
      "channel": "FASTER_PAYMENTS",
      "counterparty_name": "Internal transfer",
      "currency": "ILS",
      "description": "Incoming bank transfer",
      "direction": "credit",
      "reference": "CHKREF4102011015",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410201-1015",
      "transaction_sequence": 1015,
      "transaction_type": "incoming_transfer",
      "value_date": "2026-05-10"
    },
    "410201-16": {
      "account_id": 410201,
      "amount": 12737.5,
      "balance_after": 29868.75,
      "booked_at": "2026-05-09T14:45:00Z",
      "channel": "ACH",
      "counterparty_name": "Employer",
      "currency": "ILS",
      "description": "Salary deposit",
      "direction": "credit",
      "reference": "CHKREF4102011016",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410201-1016",
      "transaction_sequence": 1016,
      "transaction_type": "salary_credit",
      "value_date": "2026-05-09"
    },
    "410201-17": {
      "account_id": 410201,
      "amount": 354.4,
      "balance_after": 27068.8,
      "booked_at": "2026-05-08T15:52:00Z",
      "channel": "CARD",
      "counterparty_name": "Shufersal",
      "currency": "ILS",
      "description": "Supermarket purchase",
      "direction": "debit",
      "reference": "CHKREF4102011017",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410201-1017",
      "transaction_sequence": 1017,
      "transaction_type": "point_of_sale",
      "value_date": "2026-05-08"
    },
    "410201-18": {
      "account_id": 410201,
      "amount": 464.8,
      "balance_after": 26894.8,
      "booked_at": "2026-05-07T16:59:00Z",
      "channel": "ACH",
      "counterparty_name": "IEC",
      "currency": "ILS",
      "description": "Electric utility payment",
      "direction": "debit",
      "reference": "CHKREF4102011018",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410201-1018",
      "transaction_sequence": 1018,
      "transaction_type": "utility_direct_debit",
      "value_date": "2026-05-07"
    },
    "410201-19": {
      "account_id": 410201,
      "amount": 470,
      "balance_after": 27102,
      "booked_at": "2026-05-06T08:06:00Z",
      "channel": "ATM",
      "counterparty_name": "Bank ATM",
      "currency": "ILS",
      "description": "ATM cash withdrawal",
      "direction": "debit",
      "reference": "CHKREF4102011019",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410201-1019",
      "transaction_sequence": 1019,
      "transaction_type": "atm_withdrawal",
      "value_date": "2026-05-06"
    },
    "410201-2": {
      "account_id": 410201,
      "amount": 290.65,
      "balance_after": 27791.8,
      "booked_at": "2026-05-23T09:07:00Z",
      "channel": "CARD",
      "counterparty_name": "Shufersal",
      "currency": "ILS",
      "description": "Supermarket purchase",
      "direction": "debit",
      "reference": "CHKREF4102011002",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410201-1002",
      "transaction_sequence": 1002,
      "transaction_type": "point_of_sale",
      "value_date": "2026-05-23"
    },
    "410201-20": {
      "account_id": 410201,
      "amount": 2182.5,
      "balance_after": 29095.9,
      "booked_at": "2026-05-05T09:13:00Z",
      "channel": "FASTER_PAYMENTS",
      "counterparty_name": "Internal transfer",
      "currency": "ILS",
      "description": "Incoming bank transfer",
      "direction": "credit",
      "reference": "CHKREF4102011020",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410201-1020",
      "transaction_sequence": 1020,
      "transaction_type": "incoming_transfer",
      "value_date": "2026-05-05"
    },
    "410201-3": {
      "account_id": 410201,
      "amount": 418.3,
      "balance_after": 27728.8,
      "booked_at": "2026-05-22T10:14:00Z",
      "channel": "ACH",
      "counterparty_name": "IEC",
      "currency": "ILS",
      "description": "Electric utility payment",
      "direction": "debit",
      "reference": "CHKREF4102011003",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410201-1003",
      "transaction_sequence": 1003,
      "transaction_type": "utility_direct_debit",
      "value_date": "2026-05-22"
    },
    "410201-4": {
      "account_id": 410201,
      "amount": 395,
      "balance_after": 27717,
      "booked_at": "2026-05-21T11:21:00Z",
      "channel": "ATM",
      "counterparty_name": "Bank ATM",
      "currency": "ILS",
      "description": "ATM cash withdrawal",
      "direction": "debit",
      "reference": "CHKREF4102011004",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410201-1004",
      "transaction_sequence": 1004,
      "transaction_type": "atm_withdrawal",
      "value_date": "2026-05-21"
    },
    "410201-5": {
      "account_id": 410201,
      "amount": 1920,
      "balance_after": 28104.4,
      "booked_at": "2026-05-20T12:28:00Z",
      "channel": "FASTER_PAYMENTS",
      "counterparty_name": "Internal transfer",
      "currency": "ILS",
      "description": "Incoming bank transfer",
      "direction": "credit",
      "reference": "CHKREF4102011005",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410201-1005",
      "transaction_sequence": 1005,
      "transaction_type": "incoming_transfer",
      "value_date": "2026-05-20"
    },
    "410201-6": {
      "account_id": 410201,
      "amount": 12512.5,
      "balance_after": 28516.25,
      "booked_at": "2026-05-19T13:35:00Z",
      "channel": "ACH",
      "counterparty_name": "Employer",
      "currency": "ILS",
      "description": "Salary deposit",
      "direction": "credit",
      "reference": "CHKREF4102011006",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410201-1006",
      "transaction_sequence": 1006,
      "transaction_type": "salary_credit",
      "value_date": "2026-05-19"
    },
    "410201-7": {
      "account_id": 410201,
      "amount": 311.9,
      "balance_after": 27550.8,
      "booked_at": "2026-05-18T14:42:00Z",
      "channel": "CARD",
      "counterparty_name": "Shufersal",
      "currency": "ILS",
      "description": "Supermarket purchase",
      "direction": "debit",
      "reference": "CHKREF4102011007",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410201-1007",
      "transaction_sequence": 1007,
      "transaction_type": "point_of_sale",
      "value_date": "2026-05-18"
    },
    "410201-8": {
      "account_id": 410201,
      "amount": 433.8,
      "balance_after": 27450.8,
      "booked_at": "2026-05-17T15:49:00Z",
      "channel": "ACH",
      "counterparty_name": "IEC",
      "currency": "ILS",
      "description": "Electric utility payment",
      "direction": "debit",
      "reference": "CHKREF4102011008",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410201-1008",
      "transaction_sequence": 1008,
      "transaction_type": "utility_direct_debit",
      "value_date": "2026-05-17"
    },
    "410201-9": {
      "account_id": 410201,
      "amount": 420,
      "balance_after": 27512,
      "booked_at": "2026-05-16T16:56:00Z",
      "channel": "ATM",
      "counterparty_name": "Bank ATM",
      "currency": "ILS",
      "description": "ATM cash withdrawal",
      "direction": "debit",
      "reference": "CHKREF4102011009",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410201-1009",
      "transaction_sequence": 1009,
      "transaction_type": "atm_withdrawal",
      "value_date": "2026-05-16"
    },
    "410202-1": {
      "account_id": 410202,
      "amount": 12490,
      "balance_after": 18910,
      "booked_at": "2026-05-24T08:00:00Z",
      "channel": "ACH",
      "counterparty_name": "Employer",
      "currency": "ILS",
      "description": "Salary deposit",
      "direction": "credit",
      "reference": "CHKREF4102021001",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410202-1001",
      "transaction_sequence": 1001,
      "transaction_type": "salary_credit",
      "value_date": "2026-05-24"
    },
    "410202-10": {
      "account_id": 410202,
      "amount": 2097.5,
      "balance_after": 19504.9,
      "booked_at": "2026-05-15T08:03:00Z",
      "channel": "FASTER_PAYMENTS",
      "counterparty_name": "Internal transfer",
      "currency": "ILS",
      "description": "Incoming bank transfer",
      "direction": "credit",
      "reference": "CHKREF4102021010",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410202-1010",
      "transaction_sequence": 1010,
      "transaction_type": "incoming_transfer",
      "value_date": "2026-05-15"
    },
    "410202-11": {
      "account_id": 410202,
      "amount": 12715,
      "balance_after": 20262.5,
      "booked_at": "2026-05-14T09:10:00Z",
      "channel": "ACH",
      "counterparty_name": "Employer",
      "currency": "ILS",
      "description": "Salary deposit",
      "direction": "credit",
      "reference": "CHKREF4102021011",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410202-1011",
      "transaction_sequence": 1011,
      "transaction_type": "salary_credit",
      "value_date": "2026-05-14"
    },
    "410202-12": {
      "account_id": 410202,
      "amount": 423.15,
      "balance_after": 18379.8,
      "booked_at": "2026-05-13T10:17:00Z",
      "channel": "CARD",
      "counterparty_name": "Shufersal",
      "currency": "ILS",
      "description": "Supermarket purchase",
      "direction": "debit",
      "reference": "CHKREF4102021012",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410202-1012",
      "transaction_sequence": 1012,
      "transaction_type": "point_of_sale",
      "value_date": "2026-05-13"
    },
    "410202-13": {
      "account_id": 410202,
      "amount": 539.3,
      "balance_after": 18242.8,
      "booked_at": "2026-05-12T11:24:00Z",
      "channel": "ACH",
      "counterparty_name": "IEC",
      "currency": "ILS",
      "description": "Electric utility payment",
      "direction": "debit",
      "reference": "CHKREF4102021013",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410202-1013",
      "transaction_sequence": 1013,
      "transaction_type": "utility_direct_debit",
      "value_date": "2026-05-12"
    },
    "410202-14": {
      "account_id": 410202,
      "amount": 535,
      "balance_after": 18377,
      "booked_at": "2026-05-11T12:31:00Z",
      "channel": "ATM",
      "counterparty_name": "Bank ATM",
      "currency": "ILS",
      "description": "ATM cash withdrawal",
      "direction": "debit",
      "reference": "CHKREF4102021014",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410202-1014",
      "transaction_sequence": 1014,
      "transaction_type": "atm_withdrawal",
      "value_date": "2026-05-11"
    },
    "410202-15": {
      "account_id": 410202,
      "amount": 2185,
      "balance_after": 19835.4,
      "booked_at": "2026-05-10T13:38:00Z",
      "channel": "FASTER_PAYMENTS",
      "counterparty_name": "Internal transfer",
      "currency": "ILS",
      "description": "Incoming bank transfer",
      "direction": "credit",
      "reference": "CHKREF4102021015",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410202-1015",
      "transaction_sequence": 1015,
      "transaction_type": "incoming_transfer",
      "value_date": "2026-05-10"
    },
    "410202-16": {
      "account_id": 410202,
      "amount": 12827.5,
      "balance_after": 20938.75,
      "booked_at": "2026-05-09T14:45:00Z",
      "channel": "ACH",
      "counterparty_name": "Employer",
      "currency": "ILS",
      "description": "Salary deposit",
      "direction": "credit",
      "reference": "CHKREF4102021016",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410202-1016",
      "transaction_sequence": 1016,
      "transaction_type": "salary_credit",
      "value_date": "2026-05-09"
    },
    "410202-17": {
      "account_id": 410202,
      "amount": 444.4,
      "balance_after": 18138.8,
      "booked_at": "2026-05-08T15:52:00Z",
      "channel": "CARD",
      "counterparty_name": "Shufersal",
      "currency": "ILS",
      "description": "Supermarket purchase",
      "direction": "debit",
      "reference": "CHKREF4102021017",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410202-1017",
      "transaction_sequence": 1017,
      "transaction_type": "point_of_sale",
      "value_date": "2026-05-08"
    },
    "410202-18": {
      "account_id": 410202,
      "amount": 554.8,
      "balance_after": 17964.8,
      "booked_at": "2026-05-07T16:59:00Z",
      "channel": "ACH",
      "counterparty_name": "IEC",
      "currency": "ILS",
      "description": "Electric utility payment",
      "direction": "debit",
      "reference": "CHKREF4102021018",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410202-1018",
      "transaction_sequence": 1018,
      "transaction_type": "utility_direct_debit",
      "value_date": "2026-05-07"
    },
    "410202-19": {
      "account_id": 410202,
      "amount": 560,
      "balance_after": 18172,
      "booked_at": "2026-05-06T08:06:00Z",
      "channel": "ATM",
      "counterparty_name": "Bank ATM",
      "currency": "ILS",
      "description": "ATM cash withdrawal",
      "direction": "debit",
      "reference": "CHKREF4102021019",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410202-1019",
      "transaction_sequence": 1019,
      "transaction_type": "atm_withdrawal",
      "value_date": "2026-05-06"
    },
    "410202-2": {
      "account_id": 410202,
      "amount": 380.65,
      "balance_after": 18861.8,
      "booked_at": "2026-05-23T09:07:00Z",
      "channel": "CARD",
      "counterparty_name": "Shufersal",
      "currency": "ILS",
      "description": "Supermarket purchase",
      "direction": "debit",
      "reference": "CHKREF4102021002",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410202-1002",
      "transaction_sequence": 1002,
      "transaction_type": "point_of_sale",
      "value_date": "2026-05-23"
    },
    "410202-20": {
      "account_id": 410202,
      "amount": 2272.5,
      "balance_after": 20165.9,
      "booked_at": "2026-05-05T09:13:00Z",
      "channel": "FASTER_PAYMENTS",
      "counterparty_name": "Internal transfer",
      "currency": "ILS",
      "description": "Incoming bank transfer",
      "direction": "credit",
      "reference": "CHKREF4102021020",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410202-1020",
      "transaction_sequence": 1020,
      "transaction_type": "incoming_transfer",
      "value_date": "2026-05-05"
    },
    "410202-3": {
      "account_id": 410202,
      "amount": 508.3,
      "balance_after": 18798.8,
      "booked_at": "2026-05-22T10:14:00Z",
      "channel": "ACH",
      "counterparty_name": "IEC",
      "currency": "ILS",
      "description": "Electric utility payment",
      "direction": "debit",
      "reference": "CHKREF4102021003",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410202-1003",
      "transaction_sequence": 1003,
      "transaction_type": "utility_direct_debit",
      "value_date": "2026-05-22"
    },
    "410202-4": {
      "account_id": 410202,
      "amount": 485,
      "balance_after": 18787,
      "booked_at": "2026-05-21T11:21:00Z",
      "channel": "ATM",
      "counterparty_name": "Bank ATM",
      "currency": "ILS",
      "description": "ATM cash withdrawal",
      "direction": "debit",
      "reference": "CHKREF4102021004",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410202-1004",
      "transaction_sequence": 1004,
      "transaction_type": "atm_withdrawal",
      "value_date": "2026-05-21"
    },
    "410202-5": {
      "account_id": 410202,
      "amount": 2010,
      "balance_after": 19174.4,
      "booked_at": "2026-05-20T12:28:00Z",
      "channel": "FASTER_PAYMENTS",
      "counterparty_name": "Internal transfer",
      "currency": "ILS",
      "description": "Incoming bank transfer",
      "direction": "credit",
      "reference": "CHKREF4102021005",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410202-1005",
      "transaction_sequence": 1005,
      "transaction_type": "incoming_transfer",
      "value_date": "2026-05-20"
    },
    "410202-6": {
      "account_id": 410202,
      "amount": 12602.5,
      "balance_after": 19586.25,
      "booked_at": "2026-05-19T13:35:00Z",
      "channel": "ACH",
      "counterparty_name": "Employer",
      "currency": "ILS",
      "description": "Salary deposit",
      "direction": "credit",
      "reference": "CHKREF4102021006",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410202-1006",
      "transaction_sequence": 1006,
      "transaction_type": "salary_credit",
      "value_date": "2026-05-19"
    },
    "410202-7": {
      "account_id": 410202,
      "amount": 401.9,
      "balance_after": 18620.8,
      "booked_at": "2026-05-18T14:42:00Z",
      "channel": "CARD",
      "counterparty_name": "Shufersal",
      "currency": "ILS",
      "description": "Supermarket purchase",
      "direction": "debit",
      "reference": "CHKREF4102021007",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410202-1007",
      "transaction_sequence": 1007,
      "transaction_type": "point_of_sale",
      "value_date": "2026-05-18"
    },
    "410202-8": {
      "account_id": 410202,
      "amount": 523.8,
      "balance_after": 18520.8,
      "booked_at": "2026-05-17T15:49:00Z",
      "channel": "ACH",
      "counterparty_name": "IEC",
      "currency": "ILS",
      "description": "Electric utility payment",
      "direction": "debit",
      "reference": "CHKREF4102021008",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410202-1008",
      "transaction_sequence": 1008,
      "transaction_type": "utility_direct_debit",
      "value_date": "2026-05-17"
    },
    "410202-9": {
      "account_id": 410202,
      "amount": 510,
      "balance_after": 18582,
      "booked_at": "2026-05-16T16:56:00Z",
      "channel": "ATM",
      "counterparty_name": "Bank ATM",
      "currency": "ILS",
      "description": "ATM cash withdrawal",
      "direction": "debit",
      "reference": "CHKREF4102021009",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410202-1009",
      "transaction_sequence": 1009,
      "transaction_type": "atm_withdrawal",
      "value_date": "2026-05-16"
    },
    "410205-1": {
      "account_id": 410205,
      "amount": 12640,
      "balance_after": 44360,
      "booked_at": "2026-05-24T08:00:00Z",
      "channel": "ACH",
      "counterparty_name": "Employer",
      "currency": "ILS",
      "description": "Salary deposit",
      "direction": "credit",
      "reference": "CHKREF4102051001",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410205-1001",
      "transaction_sequence": 1001,
      "transaction_type": "salary_credit",
      "value_date": "2026-05-24"
    },
    "410205-10": {
      "account_id": 410205,
      "amount": 2247.5,
      "balance_after": 44954.9,
      "booked_at": "2026-05-15T08:03:00Z",
      "channel": "FASTER_PAYMENTS",
      "counterparty_name": "Internal transfer",
      "currency": "ILS",
      "description": "Incoming bank transfer",
      "direction": "credit",
      "reference": "CHKREF4102051010",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410205-1010",
      "transaction_sequence": 1010,
      "transaction_type": "incoming_transfer",
      "value_date": "2026-05-15"
    },
    "410205-11": {
      "account_id": 410205,
      "amount": 12865,
      "balance_after": 45712.5,
      "booked_at": "2026-05-14T09:10:00Z",
      "channel": "ACH",
      "counterparty_name": "Employer",
      "currency": "ILS",
      "description": "Salary deposit",
      "direction": "credit",
      "reference": "CHKREF4102051011",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410205-1011",
      "transaction_sequence": 1011,
      "transaction_type": "salary_credit",
      "value_date": "2026-05-14"
    },
    "410205-12": {
      "account_id": 410205,
      "amount": 573.15,
      "balance_after": 43829.8,
      "booked_at": "2026-05-13T10:17:00Z",
      "channel": "CARD",
      "counterparty_name": "Shufersal",
      "currency": "ILS",
      "description": "Supermarket purchase",
      "direction": "debit",
      "reference": "CHKREF4102051012",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410205-1012",
      "transaction_sequence": 1012,
      "transaction_type": "point_of_sale",
      "value_date": "2026-05-13"
    },
    "410205-13": {
      "account_id": 410205,
      "amount": 689.3,
      "balance_after": 43692.8,
      "booked_at": "2026-05-12T11:24:00Z",
      "channel": "ACH",
      "counterparty_name": "IEC",
      "currency": "ILS",
      "description": "Electric utility payment",
      "direction": "debit",
      "reference": "CHKREF4102051013",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410205-1013",
      "transaction_sequence": 1013,
      "transaction_type": "utility_direct_debit",
      "value_date": "2026-05-12"
    },
    "410205-14": {
      "account_id": 410205,
      "amount": 685,
      "balance_after": 43827,
      "booked_at": "2026-05-11T12:31:00Z",
      "channel": "ATM",
      "counterparty_name": "Bank ATM",
      "currency": "ILS",
      "description": "ATM cash withdrawal",
      "direction": "debit",
      "reference": "CHKREF4102051014",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410205-1014",
      "transaction_sequence": 1014,
      "transaction_type": "atm_withdrawal",
      "value_date": "2026-05-11"
    },
    "410205-15": {
      "account_id": 410205,
      "amount": 2335,
      "balance_after": 45285.4,
      "booked_at": "2026-05-10T13:38:00Z",
      "channel": "FASTER_PAYMENTS",
      "counterparty_name": "Internal transfer",
      "currency": "ILS",
      "description": "Incoming bank transfer",
      "direction": "credit",
      "reference": "CHKREF4102051015",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410205-1015",
      "transaction_sequence": 1015,
      "transaction_type": "incoming_transfer",
      "value_date": "2026-05-10"
    },
    "410205-16": {
      "account_id": 410205,
      "amount": 12977.5,
      "balance_after": 46388.75,
      "booked_at": "2026-05-09T14:45:00Z",
      "channel": "ACH",
      "counterparty_name": "Employer",
      "currency": "ILS",
      "description": "Salary deposit",
      "direction": "credit",
      "reference": "CHKREF4102051016",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410205-1016",
      "transaction_sequence": 1016,
      "transaction_type": "salary_credit",
      "value_date": "2026-05-09"
    },
    "410205-17": {
      "account_id": 410205,
      "amount": 594.4,
      "balance_after": 43588.8,
      "booked_at": "2026-05-08T15:52:00Z",
      "channel": "CARD",
      "counterparty_name": "Shufersal",
      "currency": "ILS",
      "description": "Supermarket purchase",
      "direction": "debit",
      "reference": "CHKREF4102051017",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410205-1017",
      "transaction_sequence": 1017,
      "transaction_type": "point_of_sale",
      "value_date": "2026-05-08"
    },
    "410205-18": {
      "account_id": 410205,
      "amount": 704.8,
      "balance_after": 43414.8,
      "booked_at": "2026-05-07T16:59:00Z",
      "channel": "ACH",
      "counterparty_name": "IEC",
      "currency": "ILS",
      "description": "Electric utility payment",
      "direction": "debit",
      "reference": "CHKREF4102051018",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410205-1018",
      "transaction_sequence": 1018,
      "transaction_type": "utility_direct_debit",
      "value_date": "2026-05-07"
    },
    "410205-19": {
      "account_id": 410205,
      "amount": 710,
      "balance_after": 43622,
      "booked_at": "2026-05-06T08:06:00Z",
      "channel": "ATM",
      "counterparty_name": "Bank ATM",
      "currency": "ILS",
      "description": "ATM cash withdrawal",
      "direction": "debit",
      "reference": "CHKREF4102051019",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410205-1019",
      "transaction_sequence": 1019,
      "transaction_type": "atm_withdrawal",
      "value_date": "2026-05-06"
    },
    "410205-2": {
      "account_id": 410205,
      "amount": 530.65,
      "balance_after": 44311.8,
      "booked_at": "2026-05-23T09:07:00Z",
      "channel": "CARD",
      "counterparty_name": "Shufersal",
      "currency": "ILS",
      "description": "Supermarket purchase",
      "direction": "debit",
      "reference": "CHKREF4102051002",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410205-1002",
      "transaction_sequence": 1002,
      "transaction_type": "point_of_sale",
      "value_date": "2026-05-23"
    },
    "410205-20": {
      "account_id": 410205,
      "amount": 2422.5,
      "balance_after": 45615.9,
      "booked_at": "2026-05-05T09:13:00Z",
      "channel": "FASTER_PAYMENTS",
      "counterparty_name": "Internal transfer",
      "currency": "ILS",
      "description": "Incoming bank transfer",
      "direction": "credit",
      "reference": "CHKREF4102051020",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410205-1020",
      "transaction_sequence": 1020,
      "transaction_type": "incoming_transfer",
      "value_date": "2026-05-05"
    },
    "410205-3": {
      "account_id": 410205,
      "amount": 658.3,
      "balance_after": 44248.8,
      "booked_at": "2026-05-22T10:14:00Z",
      "channel": "ACH",
      "counterparty_name": "IEC",
      "currency": "ILS",
      "description": "Electric utility payment",
      "direction": "debit",
      "reference": "CHKREF4102051003",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410205-1003",
      "transaction_sequence": 1003,
      "transaction_type": "utility_direct_debit",
      "value_date": "2026-05-22"
    },
    "410205-4": {
      "account_id": 410205,
      "amount": 635,
      "balance_after": 44237,
      "booked_at": "2026-05-21T11:21:00Z",
      "channel": "ATM",
      "counterparty_name": "Bank ATM",
      "currency": "ILS",
      "description": "ATM cash withdrawal",
      "direction": "debit",
      "reference": "CHKREF4102051004",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410205-1004",
      "transaction_sequence": 1004,
      "transaction_type": "atm_withdrawal",
      "value_date": "2026-05-21"
    },
    "410205-5": {
      "account_id": 410205,
      "amount": 2160,
      "balance_after": 44624.4,
      "booked_at": "2026-05-20T12:28:00Z",
      "channel": "FASTER_PAYMENTS",
      "counterparty_name": "Internal transfer",
      "currency": "ILS",
      "description": "Incoming bank transfer",
      "direction": "credit",
      "reference": "CHKREF4102051005",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410205-1005",
      "transaction_sequence": 1005,
      "transaction_type": "incoming_transfer",
      "value_date": "2026-05-20"
    },
    "410205-6": {
      "account_id": 410205,
      "amount": 12752.5,
      "balance_after": 45036.25,
      "booked_at": "2026-05-19T13:35:00Z",
      "channel": "ACH",
      "counterparty_name": "Employer",
      "currency": "ILS",
      "description": "Salary deposit",
      "direction": "credit",
      "reference": "CHKREF4102051006",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410205-1006",
      "transaction_sequence": 1006,
      "transaction_type": "salary_credit",
      "value_date": "2026-05-19"
    },
    "410205-7": {
      "account_id": 410205,
      "amount": 551.9,
      "balance_after": 44070.8,
      "booked_at": "2026-05-18T14:42:00Z",
      "channel": "CARD",
      "counterparty_name": "Shufersal",
      "currency": "ILS",
      "description": "Supermarket purchase",
      "direction": "debit",
      "reference": "CHKREF4102051007",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410205-1007",
      "transaction_sequence": 1007,
      "transaction_type": "point_of_sale",
      "value_date": "2026-05-18"
    },
    "410205-8": {
      "account_id": 410205,
      "amount": 673.8,
      "balance_after": 43970.8,
      "booked_at": "2026-05-17T15:49:00Z",
      "channel": "ACH",
      "counterparty_name": "IEC",
      "currency": "ILS",
      "description": "Electric utility payment",
      "direction": "debit",
      "reference": "CHKREF4102051008",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410205-1008",
      "transaction_sequence": 1008,
      "transaction_type": "utility_direct_debit",
      "value_date": "2026-05-17"
    },
    "410205-9": {
      "account_id": 410205,
      "amount": 660,
      "balance_after": 44032,
      "booked_at": "2026-05-16T16:56:00Z",
      "channel": "ATM",
      "counterparty_name": "Bank ATM",
      "currency": "ILS",
      "description": "ATM cash withdrawal",
      "direction": "debit",
      "reference": "CHKREF4102051009",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410205-1009",
      "transaction_sequence": 1009,
      "transaction_type": "atm_withdrawal",
      "value_date": "2026-05-16"
    },
    "410210-1": {
      "account_id": 410210,
      "amount": 12540,
      "balance_after": 32520,
      "booked_at": "2026-05-24T08:00:00Z",
      "channel": "ACH",
      "counterparty_name": "Employer",
      "currency": "ILS",
      "description": "Salary deposit",
      "direction": "credit",
      "reference": "CHKREF4102101001",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410210-1001",
      "transaction_sequence": 1001,
      "transaction_type": "salary_credit",
      "value_date": "2026-05-24"
    },
    "410210-10": {
      "account_id": 410210,
      "amount": 2147.5,
      "balance_after": 33114.9,
      "booked_at": "2026-05-15T08:03:00Z",
      "channel": "FASTER_PAYMENTS",
      "counterparty_name": "Internal transfer",
      "currency": "ILS",
      "description": "Incoming bank transfer",
      "direction": "credit",
      "reference": "CHKREF4102101010",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410210-1010",
      "transaction_sequence": 1010,
      "transaction_type": "incoming_transfer",
      "value_date": "2026-05-15"
    },
    "410210-11": {
      "account_id": 410210,
      "amount": 12765,
      "balance_after": 33872.5,
      "booked_at": "2026-05-14T09:10:00Z",
      "channel": "ACH",
      "counterparty_name": "Employer",
      "currency": "ILS",
      "description": "Salary deposit",
      "direction": "credit",
      "reference": "CHKREF4102101011",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410210-1011",
      "transaction_sequence": 1011,
      "transaction_type": "salary_credit",
      "value_date": "2026-05-14"
    },
    "410210-12": {
      "account_id": 410210,
      "amount": 473.15,
      "balance_after": 31989.8,
      "booked_at": "2026-05-13T10:17:00Z",
      "channel": "CARD",
      "counterparty_name": "Shufersal",
      "currency": "ILS",
      "description": "Supermarket purchase",
      "direction": "debit",
      "reference": "CHKREF4102101012",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410210-1012",
      "transaction_sequence": 1012,
      "transaction_type": "point_of_sale",
      "value_date": "2026-05-13"
    },
    "410210-13": {
      "account_id": 410210,
      "amount": 589.3,
      "balance_after": 31852.8,
      "booked_at": "2026-05-12T11:24:00Z",
      "channel": "ACH",
      "counterparty_name": "IEC",
      "currency": "ILS",
      "description": "Electric utility payment",
      "direction": "debit",
      "reference": "CHKREF4102101013",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410210-1013",
      "transaction_sequence": 1013,
      "transaction_type": "utility_direct_debit",
      "value_date": "2026-05-12"
    },
    "410210-14": {
      "account_id": 410210,
      "amount": 585,
      "balance_after": 31987,
      "booked_at": "2026-05-11T12:31:00Z",
      "channel": "ATM",
      "counterparty_name": "Bank ATM",
      "currency": "ILS",
      "description": "ATM cash withdrawal",
      "direction": "debit",
      "reference": "CHKREF4102101014",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410210-1014",
      "transaction_sequence": 1014,
      "transaction_type": "atm_withdrawal",
      "value_date": "2026-05-11"
    },
    "410210-15": {
      "account_id": 410210,
      "amount": 2235,
      "balance_after": 33445.4,
      "booked_at": "2026-05-10T13:38:00Z",
      "channel": "FASTER_PAYMENTS",
      "counterparty_name": "Internal transfer",
      "currency": "ILS",
      "description": "Incoming bank transfer",
      "direction": "credit",
      "reference": "CHKREF4102101015",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410210-1015",
      "transaction_sequence": 1015,
      "transaction_type": "incoming_transfer",
      "value_date": "2026-05-10"
    },
    "410210-16": {
      "account_id": 410210,
      "amount": 12877.5,
      "balance_after": 34548.75,
      "booked_at": "2026-05-09T14:45:00Z",
      "channel": "ACH",
      "counterparty_name": "Employer",
      "currency": "ILS",
      "description": "Salary deposit",
      "direction": "credit",
      "reference": "CHKREF4102101016",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410210-1016",
      "transaction_sequence": 1016,
      "transaction_type": "salary_credit",
      "value_date": "2026-05-09"
    },
    "410210-17": {
      "account_id": 410210,
      "amount": 494.4,
      "balance_after": 31748.8,
      "booked_at": "2026-05-08T15:52:00Z",
      "channel": "CARD",
      "counterparty_name": "Shufersal",
      "currency": "ILS",
      "description": "Supermarket purchase",
      "direction": "debit",
      "reference": "CHKREF4102101017",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410210-1017",
      "transaction_sequence": 1017,
      "transaction_type": "point_of_sale",
      "value_date": "2026-05-08"
    },
    "410210-18": {
      "account_id": 410210,
      "amount": 604.8,
      "balance_after": 31574.8,
      "booked_at": "2026-05-07T16:59:00Z",
      "channel": "ACH",
      "counterparty_name": "IEC",
      "currency": "ILS",
      "description": "Electric utility payment",
      "direction": "debit",
      "reference": "CHKREF4102101018",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410210-1018",
      "transaction_sequence": 1018,
      "transaction_type": "utility_direct_debit",
      "value_date": "2026-05-07"
    },
    "410210-19": {
      "account_id": 410210,
      "amount": 610,
      "balance_after": 31782,
      "booked_at": "2026-05-06T08:06:00Z",
      "channel": "ATM",
      "counterparty_name": "Bank ATM",
      "currency": "ILS",
      "description": "ATM cash withdrawal",
      "direction": "debit",
      "reference": "CHKREF4102101019",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410210-1019",
      "transaction_sequence": 1019,
      "transaction_type": "atm_withdrawal",
      "value_date": "2026-05-06"
    },
    "410210-2": {
      "account_id": 410210,
      "amount": 430.65,
      "balance_after": 32471.8,
      "booked_at": "2026-05-23T09:07:00Z",
      "channel": "CARD",
      "counterparty_name": "Shufersal",
      "currency": "ILS",
      "description": "Supermarket purchase",
      "direction": "debit",
      "reference": "CHKREF4102101002",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410210-1002",
      "transaction_sequence": 1002,
      "transaction_type": "point_of_sale",
      "value_date": "2026-05-23"
    },
    "410210-20": {
      "account_id": 410210,
      "amount": 2322.5,
      "balance_after": 33775.9,
      "booked_at": "2026-05-05T09:13:00Z",
      "channel": "FASTER_PAYMENTS",
      "counterparty_name": "Internal transfer",
      "currency": "ILS",
      "description": "Incoming bank transfer",
      "direction": "credit",
      "reference": "CHKREF4102101020",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410210-1020",
      "transaction_sequence": 1020,
      "transaction_type": "incoming_transfer",
      "value_date": "2026-05-05"
    },
    "410210-3": {
      "account_id": 410210,
      "amount": 558.3,
      "balance_after": 32408.8,
      "booked_at": "2026-05-22T10:14:00Z",
      "channel": "ACH",
      "counterparty_name": "IEC",
      "currency": "ILS",
      "description": "Electric utility payment",
      "direction": "debit",
      "reference": "CHKREF4102101003",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410210-1003",
      "transaction_sequence": 1003,
      "transaction_type": "utility_direct_debit",
      "value_date": "2026-05-22"
    },
    "410210-4": {
      "account_id": 410210,
      "amount": 535,
      "balance_after": 32397,
      "booked_at": "2026-05-21T11:21:00Z",
      "channel": "ATM",
      "counterparty_name": "Bank ATM",
      "currency": "ILS",
      "description": "ATM cash withdrawal",
      "direction": "debit",
      "reference": "CHKREF4102101004",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410210-1004",
      "transaction_sequence": 1004,
      "transaction_type": "atm_withdrawal",
      "value_date": "2026-05-21"
    },
    "410210-5": {
      "account_id": 410210,
      "amount": 2060,
      "balance_after": 32784.4,
      "booked_at": "2026-05-20T12:28:00Z",
      "channel": "FASTER_PAYMENTS",
      "counterparty_name": "Internal transfer",
      "currency": "ILS",
      "description": "Incoming bank transfer",
      "direction": "credit",
      "reference": "CHKREF4102101005",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410210-1005",
      "transaction_sequence": 1005,
      "transaction_type": "incoming_transfer",
      "value_date": "2026-05-20"
    },
    "410210-6": {
      "account_id": 410210,
      "amount": 12652.5,
      "balance_after": 33196.25,
      "booked_at": "2026-05-19T13:35:00Z",
      "channel": "ACH",
      "counterparty_name": "Employer",
      "currency": "ILS",
      "description": "Salary deposit",
      "direction": "credit",
      "reference": "CHKREF4102101006",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410210-1006",
      "transaction_sequence": 1006,
      "transaction_type": "salary_credit",
      "value_date": "2026-05-19"
    },
    "410210-7": {
      "account_id": 410210,
      "amount": 451.9,
      "balance_after": 32230.8,
      "booked_at": "2026-05-18T14:42:00Z",
      "channel": "CARD",
      "counterparty_name": "Shufersal",
      "currency": "ILS",
      "description": "Supermarket purchase",
      "direction": "debit",
      "reference": "CHKREF4102101007",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410210-1007",
      "transaction_sequence": 1007,
      "transaction_type": "point_of_sale",
      "value_date": "2026-05-18"
    },
    "410210-8": {
      "account_id": 410210,
      "amount": 573.8,
      "balance_after": 32130.8,
      "booked_at": "2026-05-17T15:49:00Z",
      "channel": "ACH",
      "counterparty_name": "IEC",
      "currency": "ILS",
      "description": "Electric utility payment",
      "direction": "debit",
      "reference": "CHKREF4102101008",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410210-1008",
      "transaction_sequence": 1008,
      "transaction_type": "utility_direct_debit",
      "value_date": "2026-05-17"
    },
    "410210-9": {
      "account_id": 410210,
      "amount": 560,
      "balance_after": 32192,
      "booked_at": "2026-05-16T16:56:00Z",
      "channel": "ATM",
      "counterparty_name": "Bank ATM",
      "currency": "ILS",
      "description": "ATM cash withdrawal",
      "direction": "debit",
      "reference": "CHKREF4102101009",
      "related_account_id": 0,
      "status": "BOOKED",
      "transaction_id": "CHK-410210-1009",
      "transaction_sequence": 1009,
      "transaction_type": "atm_withdrawal",
      "value_date": "2026-05-16"
    }
  },
  "credit_card_transactions": {
    "410202-1": {
      "account_id": 410202,
      "amount": 184.9,
      "billed_amount_ils": 184.9,
      "booked_at": "2026-05-24T10:00:00Z",
      "card_present": false,
      "credit_limit_after": 24000,
      "credit_limit_before": 24000,
      "currency": "ILS",
      "description": "Retail purchase",
      "direction": "debit",
      "installments": 1,
      "merchant_category": "SHOPPING",
      "merchant_name": "Terminal X",
      "outstanding_balance_after": 3980,
      "reference": "CCDREF4102021001",
      "status": "BOOKED",
      "transaction_id": "CCD-410202-1001",
      "transaction_sequence": 1001,
      "transaction_type": "retail_purchase",
      "value_date": "2026-05-24"
    },
    "410202-10": {
      "account_id": 410202,
      "amount": 316,
      "billed_amount_ils": 316,
      "booked_at": "2026-05-15T12:57:00Z",
      "card_present": false,
      "credit_limit_after": 24000,
      "credit_limit_before": 24000,
      "currency": "ILS",
      "description": "Merchant refund",
      "direction": "credit",
      "installments": 1,
      "merchant_category": "REFUND",
      "merchant_name": "Booking.com",
      "outstanding_balance_after": 3814.4,
      "reference": "CCDREF4102021010",
      "status": "BOOKED",
      "transaction_id": "CCD-410202-1010",
      "transaction_sequence": 1010,
      "transaction_type": "refund",
      "value_date": "2026-05-15"
    },
    "410202-11": {
      "account_id": 410202,
      "amount": 205.9,
      "billed_amount_ils": 205.9,
      "booked_at": "2026-05-14T13:10:00Z",
      "card_present": false,
      "credit_limit_after": 24000,
      "credit_limit_before": 24000,
      "currency": "ILS",
      "description": "Retail purchase",
      "direction": "debit",
      "installments": 1,
      "merchant_category": "SHOPPING",
      "merchant_name": "Terminal X",
      "outstanding_balance_after": 4322,
      "reference": "CCDREF4102021011",
      "status": "BOOKED",
      "transaction_id": "CCD-410202-1011",
      "transaction_sequence": 1011,
      "transaction_type": "retail_purchase",
      "value_date": "2026-05-14"
    },
    "410202-12": {
      "account_id": 410202,
      "amount": 165.75,
      "billed_amount_ils": 165.75,
      "booked_at": "2026-05-13T14:23:00Z",
      "card_present": true,
      "credit_limit_after": 24000,
      "credit_limit_before": 24000,
      "currency": "ILS",
      "description": "Restaurant charge",
      "direction": "debit",
      "installments": 1,
      "merchant_category": "DINING",
      "merchant_name": "Cafe Landwer",
      "outstanding_balance_after": 4271.5,
      "reference": "CCDREF4102021012",
      "status": "BOOKED",
      "transaction_id": "CCD-410202-1012",
      "transaction_sequence": 1012,
      "transaction_type": "restaurant",
      "value_date": "2026-05-13"
    },
    "410202-13": {
      "account_id": 410202,
      "amount": 354.2,
      "billed_amount_ils": 354.2,
      "booked_at": "2026-05-12T15:36:00Z",
      "card_present": true,
      "credit_limit_after": 24000,
      "credit_limit_before": 24000,
      "currency": "ILS",
      "description": "Fuel station charge",
      "direction": "debit",
      "installments": 1,
      "merchant_category": "FUEL",
      "merchant_name": "Paz",
      "outstanding_balance_after": 4481.6,
      "reference": "CCDREF4102021013",
      "status": "BOOKED",
      "transaction_id": "CCD-410202-1013",
      "transaction_sequence": 1013,
      "transaction_type": "fuel",
      "value_date": "2026-05-12"
    },
    "410202-14": {
      "account_id": 410202,
      "amount": 2362.5,
      "billed_amount_ils": 2362.5,
      "booked_at": "2026-05-11T16:49:00Z",
      "card_present": false,
      "credit_limit_after": 24000,
      "credit_limit_before": 24000,
      "currency": "ILS",
      "description": "Card payment received",
      "direction": "credit",
      "installments": 1,
      "merchant_category": "PAYMENT",
      "merchant_name": "Bank payment",
      "outstanding_balance_after": 2742.4,
      "reference": "CCDREF4102021014",
      "status": "BOOKED",
      "transaction_id": "CCD-410202-1014",
      "transaction_sequence": 1014,
      "transaction_type": "payment",
      "value_date": "2026-05-11"
    },
    "410202-15": {
      "account_id": 410202,
      "amount": 336,
      "billed_amount_ils": 336,
      "booked_at": "2026-05-10T10:02:00Z",
      "card_present": false,
      "credit_limit_after": 24000,
      "credit_limit_before": 24000,
      "currency": "ILS",
      "description": "Merchant refund",
      "direction": "credit",
      "installments": 1,
      "merchant_category": "REFUND",
      "merchant_name": "Booking.com",
      "outstanding_balance_after": 3722.4,
      "reference": "CCDREF4102021015",
      "status": "BOOKED",
      "transaction_id": "CCD-410202-1015",
      "transaction_sequence": 1015,
      "transaction_type": "refund",
      "value_date": "2026-05-10"
    },
    "410202-16": {
      "account_id": 410202,
      "amount": 216.4,
      "billed_amount_ils": 216.4,
      "booked_at": "2026-05-09T11:15:00Z",
      "card_present": false,
      "credit_limit_after": 24000,
      "credit_limit_before": 24000,
      "currency": "ILS",
      "description": "Retail purchase",
      "direction": "debit",
      "installments": 1,
      "merchant_category": "SHOPPING",
      "merchant_name": "Terminal X",
      "outstanding_balance_after": 4493,
      "reference": "CCDREF4102021016",
      "status": "BOOKED",
      "transaction_id": "CCD-410202-1016",
      "transaction_sequence": 1016,
      "transaction_type": "retail_purchase",
      "value_date": "2026-05-09"
    },
    "410202-17": {
      "account_id": 410202,
      "amount": 174.5,
      "billed_amount_ils": 174.5,
      "booked_at": "2026-05-08T12:28:00Z",
      "card_present": true,
      "credit_limit_after": 24000,
      "credit_limit_before": 24000,
      "currency": "ILS",
      "description": "Restaurant charge",
      "direction": "debit",
      "installments": 1,
      "merchant_category": "DINING",
      "merchant_name": "Cafe Landwer",
      "outstanding_balance_after": 4404,
      "reference": "CCDREF4102021017",
      "status": "BOOKED",
      "transaction_id": "CCD-410202-1017",
      "transaction_sequence": 1017,
      "transaction_type": "restaurant",
      "value_date": "2026-05-08"
    },
    "410202-18": {
      "account_id": 410202,
      "amount": 371.7,
      "billed_amount_ils": 371.7,
      "booked_at": "2026-05-07T13:41:00Z",
      "card_present": true,
      "credit_limit_after": 24000,
      "credit_limit_before": 24000,
      "currency": "ILS",
      "description": "Fuel station charge",
      "direction": "debit",
      "installments": 1,
      "merchant_category": "FUEL",
      "merchant_name": "Paz",
      "outstanding_balance_after": 4690.6,
      "reference": "CCDREF4102021018",
      "status": "BOOKED",
      "transaction_id": "CCD-410202-1018",
      "transaction_sequence": 1018,
      "transaction_type": "fuel",
      "value_date": "2026-05-07"
    },
    "410202-19": {
      "account_id": 410202,
      "amount": 2425,
      "billed_amount_ils": 2425,
      "booked_at": "2026-05-06T14:54:00Z",
      "card_present": false,
      "credit_limit_after": 24000,
      "credit_limit_before": 24000,
      "currency": "ILS",
      "description": "Card payment received",
      "direction": "credit",
      "installments": 1,
      "merchant_category": "PAYMENT",
      "merchant_name": "Bank payment",
      "outstanding_balance_after": 2266.4,
      "reference": "CCDREF4102021019",
      "status": "BOOKED",
      "transaction_id": "CCD-410202-1019",
      "transaction_sequence": 1019,
      "transaction_type": "payment",
      "value_date": "2026-05-06"
    },
    "410202-2": {
      "account_id": 410202,
      "amount": 148.25,
      "billed_amount_ils": 148.25,
      "booked_at": "2026-05-23T11:13:00Z",
      "card_present": true,
      "credit_limit_after": 24000,
      "credit_limit_before": 24000,
      "currency": "ILS",
      "description": "Restaurant charge",
      "direction": "debit",
      "installments": 1,
      "merchant_category": "DINING",
      "merchant_name": "Cafe Landwer",
      "outstanding_balance_after": 4006.5,
      "reference": "CCDREF4102021002",
      "status": "BOOKED",
      "transaction_id": "CCD-410202-1002",
      "transaction_sequence": 1002,
      "transaction_type": "restaurant",
      "value_date": "2026-05-23"
    },
    "410202-20": {
      "account_id": 410202,
      "amount": 356,
      "billed_amount_ils": 356,
      "booked_at": "2026-05-05T15:07:00Z",
      "card_present": false,
      "credit_limit_after": 24000,
      "credit_limit_before": 24000,
      "currency": "ILS",
      "description": "Merchant refund",
      "direction": "credit",
      "installments": 1,
      "merchant_category": "REFUND",
      "merchant_name": "Booking.com",
      "outstanding_balance_after": 3630.4,
      "reference": "CCDREF4102021020",
      "status": "BOOKED",
      "transaction_id": "CCD-410202-1020",
      "transaction_sequence": 1020,
      "transaction_type": "refund",
      "value_date": "2026-05-05"
    },
    "410202-3": {
      "account_id": 410202,
      "amount": 319.2,
      "billed_amount_ils": 319.2,
      "booked_at": "2026-05-22T12:26:00Z",
      "card_present": true,
      "credit_limit_after": 24000,
      "credit_limit_before": 24000,
      "currency": "ILS",
      "description": "Fuel station charge",
      "direction": "debit",
      "installments": 1,
      "merchant_category": "FUEL",
      "merchant_name": "Paz",
      "outstanding_balance_after": 4063.6,
      "reference": "CCDREF4102021003",
      "status": "BOOKED",
      "transaction_id": "CCD-410202-1003",
      "transaction_sequence": 1003,
      "transaction_type": "fuel",
      "value_date": "2026-05-22"
    },
    "410202-4": {
      "account_id": 410202,
      "amount": 2237.5,
      "billed_amount_ils": 2237.5,
      "booked_at": "2026-05-21T13:39:00Z",
      "card_present": false,
      "credit_limit_after": 24000,
      "credit_limit_before": 24000,
      "currency": "ILS",
      "description": "Card payment received",
      "direction": "credit",
      "installments": 1,
      "merchant_category": "PAYMENT",
      "merchant_name": "Bank payment",
      "outstanding_balance_after": 3694.4,
      "reference": "CCDREF4102021004",
      "status": "BOOKED",
      "transaction_id": "CCD-410202-1004",
      "transaction_sequence": 1004,
      "transaction_type": "payment",
      "value_date": "2026-05-21"
    },
    "410202-5": {
      "account_id": 410202,
      "amount": 296,
      "billed_amount_ils": 296,
      "booked_at": "2026-05-20T14:52:00Z",
      "card_present": false,
      "credit_limit_after": 24000,
      "credit_limit_before": 24000,
      "currency": "ILS",
      "description": "Merchant refund",
      "direction": "credit",
      "installments": 1,
      "merchant_category": "REFUND",
      "merchant_name": "Booking.com",
      "outstanding_balance_after": 3906.4,
      "reference": "CCDREF4102021005",
      "status": "BOOKED",
      "transaction_id": "CCD-410202-1005",
      "transaction_sequence": 1005,
      "transaction_type": "refund",
      "value_date": "2026-05-20"
    },
    "410202-6": {
      "account_id": 410202,
      "amount": 195.4,
      "billed_amount_ils": 195.4,
      "booked_at": "2026-05-19T15:05:00Z",
      "card_present": false,
      "credit_limit_after": 24000,
      "credit_limit_before": 24000,
      "currency": "ILS",
      "description": "Retail purchase",
      "direction": "debit",
      "installments": 1,
      "merchant_category": "SHOPPING",
      "merchant_name": "Terminal X",
      "outstanding_balance_after": 4151,
      "reference": "CCDREF4102021006",
      "status": "BOOKED",
      "transaction_id": "CCD-410202-1006",
      "transaction_sequence": 1006,
      "transaction_type": "retail_purchase",
      "value_date": "2026-05-19"
    },
    "410202-7": {
      "account_id": 410202,
      "amount": 157,
      "billed_amount_ils": 157,
      "booked_at": "2026-05-18T16:18:00Z",
      "card_present": true,
      "credit_limit_after": 24000,
      "credit_limit_before": 24000,
      "currency": "ILS",
      "description": "Restaurant charge",
      "direction": "debit",
      "installments": 1,
      "merchant_category": "DINING",
      "merchant_name": "Cafe Landwer",
      "outstanding_balance_after": 4139,
      "reference": "CCDREF4102021007",
      "status": "BOOKED",
      "transaction_id": "CCD-410202-1007",
      "transaction_sequence": 1007,
      "transaction_type": "restaurant",
      "value_date": "2026-05-18"
    },
    "410202-8": {
      "account_id": 410202,
      "amount": 336.7,
      "billed_amount_ils": 336.7,
      "booked_at": "2026-05-17T10:31:00Z",
      "card_present": true,
      "credit_limit_after": 24000,
      "credit_limit_before": 24000,
      "currency": "ILS",
      "description": "Fuel station charge",
      "direction": "debit",
      "installments": 1,
      "merchant_category": "FUEL",
      "merchant_name": "Paz",
      "outstanding_balance_after": 4272.6,
      "reference": "CCDREF4102021008",
      "status": "BOOKED",
      "transaction_id": "CCD-410202-1008",
      "transaction_sequence": 1008,
      "transaction_type": "fuel",
      "value_date": "2026-05-17"
    },
    "410202-9": {
      "account_id": 410202,
      "amount": 2300,
      "billed_amount_ils": 2300,
      "booked_at": "2026-05-16T11:44:00Z",
      "card_present": false,
      "credit_limit_after": 24000,
      "credit_limit_before": 24000,
      "currency": "ILS",
      "description": "Card payment received",
      "direction": "credit",
      "installments": 1,
      "merchant_category": "PAYMENT",
      "merchant_name": "Bank payment",
      "outstanding_balance_after": 3218.4,
      "reference": "CCDREF4102021009",
      "status": "BOOKED",
      "transaction_id": "CCD-410202-1009",
      "transaction_sequence": 1009,
      "transaction_type": "payment",
      "value_date": "2026-05-16"
    },
    "410209-1": {
      "account_id": 410209,
      "amount": 264.9,
      "billed_amount_ils": 264.9,
      "booked_at": "2026-05-24T10:00:00Z",
      "card_present": false,
      "credit_limit_after": 40000,
      "credit_limit_before": 40000,
      "currency": "ILS",
      "description": "Retail purchase",
      "direction": "debit",
      "installments": 1,
      "merchant_category": "SHOPPING",
      "merchant_name": "Terminal X",
      "outstanding_balance_after": 11940,
      "reference": "CCDREF4102091001",
      "status": "BOOKED",
      "transaction_id": "CCD-410209-1001",
      "transaction_sequence": 1001,
      "transaction_type": "retail_purchase",
      "value_date": "2026-05-24"
    },
    "410209-10": {
      "account_id": 410209,
      "amount": 396,
      "billed_amount_ils": 396,
      "booked_at": "2026-05-15T12:57:00Z",
      "card_present": false,
      "credit_limit_after": 40000,
      "credit_limit_before": 40000,
      "currency": "ILS",
      "description": "Merchant refund",
      "direction": "credit",
      "installments": 1,
      "merchant_category": "REFUND",
      "merchant_name": "Booking.com",
      "outstanding_balance_after": 11774.4,
      "reference": "CCDREF4102091010",
      "status": "BOOKED",
      "transaction_id": "CCD-410209-1010",
      "transaction_sequence": 1010,
      "transaction_type": "refund",
      "value_date": "2026-05-15"
    },
    "410209-11": {
      "account_id": 410209,
      "amount": 285.9,
      "billed_amount_ils": 285.9,
      "booked_at": "2026-05-14T13:10:00Z",
      "card_present": false,
      "credit_limit_after": 40000,
      "credit_limit_before": 40000,
      "currency": "ILS",
      "description": "Retail purchase",
      "direction": "debit",
      "installments": 1,
      "merchant_category": "SHOPPING",
      "merchant_name": "Terminal X",
      "outstanding_balance_after": 12282,
      "reference": "CCDREF4102091011",
      "status": "BOOKED",
      "transaction_id": "CCD-410209-1011",
      "transaction_sequence": 1011,
      "transaction_type": "retail_purchase",
      "value_date": "2026-05-14"
    },
    "410209-12": {
      "account_id": 410209,
      "amount": 245.75,
      "billed_amount_ils": 245.75,
      "booked_at": "2026-05-13T14:23:00Z",
      "card_present": true,
      "credit_limit_after": 40000,
      "credit_limit_before": 40000,
      "currency": "ILS",
      "description": "Restaurant charge",
      "direction": "debit",
      "installments": 1,
      "merchant_category": "DINING",
      "merchant_name": "Cafe Landwer",
      "outstanding_balance_after": 12231.5,
      "reference": "CCDREF4102091012",
      "status": "BOOKED",
      "transaction_id": "CCD-410209-1012",
      "transaction_sequence": 1012,
      "transaction_type": "restaurant",
      "value_date": "2026-05-13"
    },
    "410209-13": {
      "account_id": 410209,
      "amount": 434.2,
      "billed_amount_ils": 434.2,
      "booked_at": "2026-05-12T15:36:00Z",
      "card_present": true,
      "credit_limit_after": 40000,
      "credit_limit_before": 40000,
      "currency": "ILS",
      "description": "Fuel station charge",
      "direction": "debit",
      "installments": 1,
      "merchant_category": "FUEL",
      "merchant_name": "Paz",
      "outstanding_balance_after": 12441.6,
      "reference": "CCDREF4102091013",
      "status": "BOOKED",
      "transaction_id": "CCD-410209-1013",
      "transaction_sequence": 1013,
      "transaction_type": "fuel",
      "value_date": "2026-05-12"
    },
    "410209-14": {
      "account_id": 410209,
      "amount": 2442.5,
      "billed_amount_ils": 2442.5,
      "booked_at": "2026-05-11T16:49:00Z",
      "card_present": false,
      "credit_limit_after": 40000,
      "credit_limit_before": 40000,
      "currency": "ILS",
      "description": "Card payment received",
      "direction": "credit",
      "installments": 1,
      "merchant_category": "PAYMENT",
      "merchant_name": "Bank payment",
      "outstanding_balance_after": 10702.4,
      "reference": "CCDREF4102091014",
      "status": "BOOKED",
      "transaction_id": "CCD-410209-1014",
      "transaction_sequence": 1014,
      "transaction_type": "payment",
      "value_date": "2026-05-11"
    },
    "410209-15": {
      "account_id": 410209,
      "amount": 416,
      "billed_amount_ils": 416,
      "booked_at": "2026-05-10T10:02:00Z",
      "card_present": false,
      "credit_limit_after": 40000,
      "credit_limit_before": 40000,
      "currency": "ILS",
      "description": "Merchant refund",
      "direction": "credit",
      "installments": 1,
      "merchant_category": "REFUND",
      "merchant_name": "Booking.com",
      "outstanding_balance_after": 11682.4,
      "reference": "CCDREF4102091015",
      "status": "BOOKED",
      "transaction_id": "CCD-410209-1015",
      "transaction_sequence": 1015,
      "transaction_type": "refund",
      "value_date": "2026-05-10"
    },
    "410209-16": {
      "account_id": 410209,
      "amount": 296.4,
      "billed_amount_ils": 296.4,
      "booked_at": "2026-05-09T11:15:00Z",
      "card_present": false,
      "credit_limit_after": 40000,
      "credit_limit_before": 40000,
      "currency": "ILS",
      "description": "Retail purchase",
      "direction": "debit",
      "installments": 1,
      "merchant_category": "SHOPPING",
      "merchant_name": "Terminal X",
      "outstanding_balance_after": 12453,
      "reference": "CCDREF4102091016",
      "status": "BOOKED",
      "transaction_id": "CCD-410209-1016",
      "transaction_sequence": 1016,
      "transaction_type": "retail_purchase",
      "value_date": "2026-05-09"
    },
    "410209-17": {
      "account_id": 410209,
      "amount": 254.5,
      "billed_amount_ils": 254.5,
      "booked_at": "2026-05-08T12:28:00Z",
      "card_present": true,
      "credit_limit_after": 40000,
      "credit_limit_before": 40000,
      "currency": "ILS",
      "description": "Restaurant charge",
      "direction": "debit",
      "installments": 1,
      "merchant_category": "DINING",
      "merchant_name": "Cafe Landwer",
      "outstanding_balance_after": 12364,
      "reference": "CCDREF4102091017",
      "status": "BOOKED",
      "transaction_id": "CCD-410209-1017",
      "transaction_sequence": 1017,
      "transaction_type": "restaurant",
      "value_date": "2026-05-08"
    },
    "410209-18": {
      "account_id": 410209,
      "amount": 451.7,
      "billed_amount_ils": 451.7,
      "booked_at": "2026-05-07T13:41:00Z",
      "card_present": true,
      "credit_limit_after": 40000,
      "credit_limit_before": 40000,
      "currency": "ILS",
      "description": "Fuel station charge",
      "direction": "debit",
      "installments": 1,
      "merchant_category": "FUEL",
      "merchant_name": "Paz",
      "outstanding_balance_after": 12650.6,
      "reference": "CCDREF4102091018",
      "status": "BOOKED",
      "transaction_id": "CCD-410209-1018",
      "transaction_sequence": 1018,
      "transaction_type": "fuel",
      "value_date": "2026-05-07"
    },
    "410209-19": {
      "account_id": 410209,
      "amount": 2505,
      "billed_amount_ils": 2505,
      "booked_at": "2026-05-06T14:54:00Z",
      "card_present": false,
      "credit_limit_after": 40000,
      "credit_limit_before": 40000,
      "currency": "ILS",
      "description": "Card payment received",
      "direction": "credit",
      "installments": 1,
      "merchant_category": "PAYMENT",
      "merchant_name": "Bank payment",
      "outstanding_balance_after": 10226.4,
      "reference": "CCDREF4102091019",
      "status": "BOOKED",
      "transaction_id": "CCD-410209-1019",
      "transaction_sequence": 1019,
      "transaction_type": "payment",
      "value_date": "2026-05-06"
    },
    "410209-2": {
      "account_id": 410209,
      "amount": 228.25,
      "billed_amount_ils": 228.25,
      "booked_at": "2026-05-23T11:13:00Z",
      "card_present": true,
      "credit_limit_after": 40000,
      "credit_limit_before": 40000,
      "currency": "ILS",
      "description": "Restaurant charge",
      "direction": "debit",
      "installments": 1,
      "merchant_category": "DINING",
      "merchant_name": "Cafe Landwer",
      "outstanding_balance_after": 11966.5,
      "reference": "CCDREF4102091002",
      "status": "BOOKED",
      "transaction_id": "CCD-410209-1002",
      "transaction_sequence": 1002,
      "transaction_type": "restaurant",
      "value_date": "2026-05-23"
    },
    "410209-20": {
      "account_id": 410209,
      "amount": 436,
      "billed_amount_ils": 436,
      "booked_at": "2026-05-05T15:07:00Z",
      "card_present": false,
      "credit_limit_after": 40000,
      "credit_limit_before": 40000,
      "currency": "ILS",
      "description": "Merchant refund",
      "direction": "credit",
      "installments": 1,
      "merchant_category": "REFUND",
      "merchant_name": "Booking.com",
      "outstanding_balance_after": 11590.4,
      "reference": "CCDREF4102091020",
      "status": "BOOKED",
      "transaction_id": "CCD-410209-1020",
      "transaction_sequence": 1020,
      "transaction_type": "refund",
      "value_date": "2026-05-05"
    },
    "410209-3": {
      "account_id": 410209,
      "amount": 399.2,
      "billed_amount_ils": 399.2,
      "booked_at": "2026-05-22T12:26:00Z",
      "card_present": true,
      "credit_limit_after": 40000,
      "credit_limit_before": 40000,
      "currency": "ILS",
      "description": "Fuel station charge",
      "direction": "debit",
      "installments": 1,
      "merchant_category": "FUEL",
      "merchant_name": "Paz",
      "outstanding_balance_after": 12023.6,
      "reference": "CCDREF4102091003",
      "status": "BOOKED",
      "transaction_id": "CCD-410209-1003",
      "transaction_sequence": 1003,
      "transaction_type": "fuel",
      "value_date": "2026-05-22"
    },
    "410209-4": {
      "account_id": 410209,
      "amount": 2317.5,
      "billed_amount_ils": 2317.5,
      "booked_at": "2026-05-21T13:39:00Z",
      "card_present": false,
      "credit_limit_after": 40000,
      "credit_limit_before": 40000,
      "currency": "ILS",
      "description": "Card payment received",
      "direction": "credit",
      "installments": 1,
      "merchant_category": "PAYMENT",
      "merchant_name": "Bank payment",
      "outstanding_balance_after": 11654.4,
      "reference": "CCDREF4102091004",
      "status": "BOOKED",
      "transaction_id": "CCD-410209-1004",
      "transaction_sequence": 1004,
      "transaction_type": "payment",
      "value_date": "2026-05-21"
    },
    "410209-5": {
      "account_id": 410209,
      "amount": 376,
      "billed_amount_ils": 376,
      "booked_at": "2026-05-20T14:52:00Z",
      "card_present": false,
      "credit_limit_after": 40000,
      "credit_limit_before": 40000,
      "currency": "ILS",
      "description": "Merchant refund",
      "direction": "credit",
      "installments": 1,
      "merchant_category": "REFUND",
      "merchant_name": "Booking.com",
      "outstanding_balance_after": 11866.4,
      "reference": "CCDREF4102091005",
      "status": "BOOKED",
      "transaction_id": "CCD-410209-1005",
      "transaction_sequence": 1005,
      "transaction_type": "refund",
      "value_date": "2026-05-20"
    },
    "410209-6": {
      "account_id": 410209,
      "amount": 275.4,
      "billed_amount_ils": 275.4,
      "booked_at": "2026-05-19T15:05:00Z",
      "card_present": false,
      "credit_limit_after": 40000,
      "credit_limit_before": 40000,
      "currency": "ILS",
      "description": "Retail purchase",
      "direction": "debit",
      "installments": 1,
      "merchant_category": "SHOPPING",
      "merchant_name": "Terminal X",
      "outstanding_balance_after": 12111,
      "reference": "CCDREF4102091006",
      "status": "BOOKED",
      "transaction_id": "CCD-410209-1006",
      "transaction_sequence": 1006,
      "transaction_type": "retail_purchase",
      "value_date": "2026-05-19"
    },
    "410209-7": {
      "account_id": 410209,
      "amount": 237,
      "billed_amount_ils": 237,
      "booked_at": "2026-05-18T16:18:00Z",
      "card_present": true,
      "credit_limit_after": 40000,
      "credit_limit_before": 40000,
      "currency": "ILS",
      "description": "Restaurant charge",
      "direction": "debit",
      "installments": 1,
      "merchant_category": "DINING",
      "merchant_name": "Cafe Landwer",
      "outstanding_balance_after": 12099,
      "reference": "CCDREF4102091007",
      "status": "BOOKED",
      "transaction_id": "CCD-410209-1007",
      "transaction_sequence": 1007,
      "transaction_type": "restaurant",
      "value_date": "2026-05-18"
    },
    "410209-8": {
      "account_id": 410209,
      "amount": 416.7,
      "billed_amount_ils": 416.7,
      "booked_at": "2026-05-17T10:31:00Z",
      "card_present": true,
      "credit_limit_after": 40000,
      "credit_limit_before": 40000,
      "currency": "ILS",
      "description": "Fuel station charge",
      "direction": "debit",
      "installments": 1,
      "merchant_category": "FUEL",
      "merchant_name": "Paz",
      "outstanding_balance_after": 12232.6,
      "reference": "CCDREF4102091008",
      "status": "BOOKED",
      "transaction_id": "CCD-410209-1008",
      "transaction_sequence": 1008,
      "transaction_type": "fuel",
      "value_date": "2026-05-17"
    },
    "410209-9": {
      "account_id": 410209,
      "amount": 2380,
      "billed_amount_ils": 2380,
      "booked_at": "2026-05-16T11:44:00Z",
      "card_present": false,
      "credit_limit_after": 40000,
      "credit_limit_before": 40000,
      "currency": "ILS",
      "description": "Card payment received",
      "direction": "credit",
      "installments": 1,
      "merchant_category": "PAYMENT",
      "merchant_name": "Bank payment",
      "outstanding_balance_after": 11178.4,
      "reference": "CCDREF4102091009",
      "status": "BOOKED",
      "transaction_id": "CCD-410209-1009",
      "transaction_sequence": 1009,
      "transaction_type": "payment",
      "value_date": "2026-05-16"
    }
  },
  "credit_cards": {
    "410202": {
      "account_id": 410202,
      "apr": 15.9,
      "authorized_users": [],
      "available_credit": 19819.78,
      "card_network": "Visa",
      "card_number_masked": "**** 2202",
      "credit_limit": 24000,
      "current_balance": 4180.22,
      "minimum_payment_due": 185,
      "payment_due_date": "2026-06-10",
      "product_id": "CC-410202",
      "rewards_points": 48210,
      "statement_balance": 3901.2
    },
    "410209": {
      "account_id": 410209,
      "apr": 17.4,
      "authorized_users": [
        "David Mizrahi"
      ],
      "available_credit": 27119.25,
      "card_network": "Mastercard",
      "card_number_masked": "**** 2209",
      "credit_limit": 40000,
      "current_balance": 12880.75,
      "minimum_payment_due": 620,
      "payment_due_date": "2026-06-14",
      "product_id": "CC-410209",
      "rewards_points": 128440,
      "statement_balance": 12042.6
    }
  },
  "customer_details": {
    "036255388": {
      "address": {
        "city": "Tel Aviv",
        "country": "IL",
        "line1": "25 HaBarzel Street",
        "postal_code": "6971010",
        "state": "TA"
      },
      "age": 46,
      "customer_id": 36255388,
      "customer_since": "2024-09-01",
      "date_of_birth": "1979-08-10",
      "digital_enrollment": true,
      "email": "yosi.katzir@gmail.com",
      "employer": "Independent Consultant",
      "first_name": "Yosi",
      "full_name": "Yosi Katzir",
      "gender": "Male",
      "household_id": "HH-4001",
      "kyc_status": "Verified",
      "last_name": "Katzir",
      "marital_status": "Not disclosed",
      "marketing_opt_in": false,
      "monthly_income_ils": 56300,
      "national_id": 36255388,
      "notes": "Single-account user-provided profile. Phone number is a seeded placeholder because no phone number was supplied.",
      "occupation": "Technology Consultant",
      "personal_passkey": "1234",
      "phone_number": "0503625538",
      "preferred_contact_channel": "Email",
      "preferred_language": "he-IL",
      "risk_profile": "Balanced",
      "segment": "Mass Affluent"
    },
    "200000008": {
      "address": {
        "city": "Tel Aviv",
        "country": "IL",
        "line1": "12 Herzl Street",
        "postal_code": "6100001",
        "state": "TA"
      },
      "age": 36,
      "customer_id": 200000008,
      "customer_since": "2019-02-14",
      "date_of_birth": "1989-11-03",
      "digital_enrollment": true,
      "email": "alice.levi@examplebank.test",
      "employer": "Northwind Studio",
      "first_name": "Alice",
      "full_name": "Alice Levi",
      "gender": "Female",
      "household_id": "HH-1001",
      "kyc_status": "Verified",
      "last_name": "Levi",
      "marital_status": "Married",
      "marketing_opt_in": true,
      "monthly_income_ils": 42150,
      "national_id": 200000008,
      "notes": "Single-customer single-account scenario.",
      "occupation": "Product Designer",
      "personal_passkey": "ALICE-4821",
      "phone_number": "0507687051",
      "preferred_contact_channel": "SMS",
      "preferred_language": "en-US",
      "risk_profile": "Moderate",
      "segment": "Affluent"
    },
    "200000016": {
      "address": {
        "city": "Haifa",
        "country": "IL",
        "line1": "88 HaNassi Boulevard",
        "postal_code": "3300008",
        "state": "HA"
      },
      "age": 42,
      "customer_id": 200000016,
      "customer_since": "2017-09-08",
      "date_of_birth": "1984-01-19",
      "digital_enrollment": true,
      "email": "ben.cohen@examplebank.test",
      "employer": "Pacific Freight IL",
      "first_name": "Ben",
      "full_name": "Ben Cohen",
      "gender": "Male",
      "household_id": "HH-1002",
      "kyc_status": "Verified",
      "last_name": "Cohen",
      "marital_status": "Single",
      "marketing_opt_in": false,
      "monthly_income_ils": 51700,
      "national_id": 200000016,
      "notes": "One-customer two-accounts scenario.",
      "occupation": "Operations Manager",
      "personal_passkey": "BEN-7719",
      "phone_number": "0524412308",
      "preferred_contact_channel": "Email",
      "preferred_language": "he-IL",
      "risk_profile": "Balanced",
      "segment": "Mass Affluent"
    },
    "200000024": {
      "address": {
        "city": "Jerusalem",
        "country": "IL",
        "line1": "19 Palmach Road",
        "postal_code": "9100002",
        "state": "JM"
      },
      "age": 29,
      "customer_id": 200000024,
      "customer_since": "2021-03-12",
      "date_of_birth": "1996-06-28",
      "digital_enrollment": true,
      "email": "carla.haddad@examplebank.test",
      "employer": "Urban Foundry IL",
      "first_name": "Carla",
      "full_name": "Carla Haddad",
      "gender": "Female",
      "household_id": "HH-2001",
      "kyc_status": "Verified",
      "last_name": "Haddad",
      "marital_status": "Married",
      "marketing_opt_in": true,
      "monthly_income_ils": 33600,
      "national_id": 200000024,
      "notes": "Shared mortgage scenario with David Mizrahi.",
      "occupation": "Architect",
      "personal_passkey": "CARLA-6195",
      "phone_number": "0548821904",
      "preferred_contact_channel": "Phone",
      "preferred_language": "ar-IL",
      "risk_profile": "Conservative",
      "segment": "Retail"
    },
    "200000032": {
      "address": {
        "city": "Ramat Gan",
        "country": "IL",
        "line1": "7 Bialik Street",
        "postal_code": "5250007",
        "state": "TA"
      },
      "age": 51,
      "customer_id": 200000032,
      "customer_since": "2015-11-20",
      "date_of_birth": "1975-02-10",
      "digital_enrollment": true,
      "email": "david.mizrahi@examplebank.test",
      "employer": "Atlas Energy IL",
      "first_name": "David",
      "full_name": "David Mizrahi",
      "gender": "Male",
      "household_id": "HH-3001",
      "kyc_status": "Verified",
      "last_name": "Mizrahi",
      "marital_status": "Married",
      "marketing_opt_in": true,
      "monthly_income_ils": 98400,
      "national_id": 200000032,
      "notes": "Shared mortgage and multi-account shared-household scenario.",
      "occupation": "Commercial Director",
      "personal_passkey": "DAVID-3084",
      "phone_number": "0586134472",
      "preferred_contact_channel": "SMS",
      "preferred_language": "he-IL",
      "risk_profile": "Growth",
      "segment": "Private"
    },
    "200000040": {
      "address": {
        "city": "Ramat Gan",
        "country": "IL",
        "line1": "7 Bialik Street",
        "postal_code": "5250007",
        "state": "TA"
      },
      "age": 47,
      "customer_id": 200000040,
      "customer_since": "2016-08-05",
      "date_of_birth": "1979-04-25",
      "digital_enrollment": true,
      "email": "emma.rabinovich@examplebank.test",
      "employer": "Rabinovich Advisory",
      "first_name": "Emma",
      "full_name": "Emma Rabinovich",
      "gender": "Female",
      "household_id": "HH-3001",
      "kyc_status": "Verified",
      "last_name": "Rabinovich",
      "marital_status": "Married",
      "marketing_opt_in": false,
      "monthly_income_ils": 85100,
      "national_id": 200000040,
      "notes": "Joint-household scenario with David Mizrahi plus personal card.",
      "occupation": "Strategy Consultant",
      "personal_passkey": "EMMA-9442",
      "phone_number": "0532901186",
      "preferred_contact_channel": "Email",
      "preferred_language": "ru-RU",
      "risk_profile": "Moderate",
      "segment": "Private"
    }
  },
  "foreign_currency_accounts": {
    "410207": {
      "account_id": 410207,
      "exchange_margin_bps": 40,
      "fx_wallets": [
        {
          "available_balance": 68520.44,
          "balance": 68520.44,
          "currency": "ILS"
        },
        {
          "available_balance": 8420.1,
          "balance": 8420.1,
          "currency": "USD"
        },
        {
          "available_balance": 6210.25,
          "balance": 6210.25,
          "currency": "EUR"
        },
        {
          "available_balance": 3180.9,
          "balance": 3180.9,
          "currency": "GBP"
        }
      ],
      "iban": "IL620108000000410207",
      "international_wire_enabled": true,
      "last_fx_trade": {
        "bought_amount": 1921.84,
        "from_currency": "ILS",
        "rate": 0.24023,
        "sold_amount": 8000,
        "to_currency": "EUR",
        "trade_date": "2026-05-18"
      },
      "linked_card_last4": "2207",
      "primary_currency": "ILS",
      "product_id": "FX-410207"
    }
  },
  "foreign_currency_transactions": {
    "410207-1": {
      "account_id": 410207,
      "booked_at": "2026-05-24T11:00:00Z",
      "channel": "GLOBAL_BANKING",
      "description": "ILS to EUR conversion",
      "direction": "debit",
      "fee_amount": 16,
      "fx_rate": 0.24054,
      "reference": "FXREF4102071001",
      "related_account_id": 0,
      "source_amount": 4200,
      "source_currency": "ILS",
      "status": "BOOKED",
      "target_amount": 1010.25,
      "target_currency": "EUR",
      "transaction_id": "FXW-410207-1001",
      "transaction_sequence": 1001,
      "transaction_type": "fx_buy_eur",
      "value_date": "2026-05-24",
      "wallet_balance_after": 68100
    },
    "410207-10": {
      "account_id": 410207,
      "booked_at": "2026-05-15T14:33:00Z",
      "channel": "GLOBAL_BANKING",
      "description": "Cash load to ILS wallet",
      "direction": "credit",
      "fee_amount": 0,
      "fx_rate": 1,
      "reference": "FXREF4102071010",
      "related_account_id": 0,
      "source_amount": 2962,
      "source_currency": "ILS",
      "status": "BOOKED",
      "target_amount": 2962,
      "target_currency": "ILS",
      "transaction_id": "FXW-410207-1010",
      "transaction_sequence": 1010,
      "transaction_type": "cash_load",
      "value_date": "2026-05-15",
      "wallet_balance_after": 68784
    },
    "410207-11": {
      "account_id": 410207,
      "booked_at": "2026-05-14T15:50:00Z",
      "channel": "GLOBAL_BANKING",
      "description": "ILS to EUR conversion",
      "direction": "debit",
      "fee_amount": 18.5,
      "fx_rate": 0.24154,
      "reference": "FXREF4102071011",
      "related_account_id": 0,
      "source_amount": 4550,
      "source_currency": "ILS",
      "status": "BOOKED",
      "target_amount": 1091.25,
      "target_currency": "EUR",
      "transaction_id": "FXW-410207-1011",
      "transaction_sequence": 1011,
      "transaction_type": "fx_buy_eur",
      "value_date": "2026-05-14",
      "wallet_balance_after": 69325
    },
    "410207-12": {
      "account_id": 410207,
      "booked_at": "2026-05-13T16:07:00Z",
      "channel": "GLOBAL_BANKING",
      "description": "ILS to USD conversion",
      "direction": "debit",
      "fee_amount": 21.3,
      "fx_rate": 0.27211,
      "reference": "FXREF4102071012",
      "related_account_id": 0,
      "source_amount": 5508,
      "source_currency": "ILS",
      "status": "BOOKED",
      "target_amount": 1489.6,
      "target_currency": "USD",
      "transaction_id": "FXW-410207-1012",
      "transaction_sequence": 1012,
      "transaction_type": "fx_buy_usd",
      "value_date": "2026-05-13",
      "wallet_balance_after": 69354
    },
    "410207-13": {
      "account_id": 410207,
      "booked_at": "2026-05-12T11:24:00Z",
      "channel": "GLOBAL_BANKING",
      "description": "Card purchase abroad",
      "direction": "debit",
      "fee_amount": 0,
      "fx_rate": 1,
      "reference": "FXREF4102071013",
      "related_account_id": 0,
      "source_amount": 216,
      "source_currency": "EUR",
      "status": "BOOKED",
      "target_amount": 216,
      "target_currency": "EUR",
      "transaction_id": "FXW-410207-1013",
      "transaction_sequence": 1013,
      "transaction_type": "international_card_purchase",
      "value_date": "2026-05-12",
      "wallet_balance_after": 67836
    },
    "410207-14": {
      "account_id": 410207,
      "booked_at": "2026-05-11T12:41:00Z",
      "channel": "GLOBAL_BANKING",
      "description": "Incoming foreign currency wire",
      "direction": "credit",
      "fee_amount": 0,
      "fx_rate": 1,
      "reference": "FXREF4102071014",
      "related_account_id": 0,
      "source_amount": 1406,
      "source_currency": "USD",
      "status": "BOOKED",
      "target_amount": 1406,
      "target_currency": "USD",
      "transaction_id": "FXW-410207-1014",
      "transaction_sequence": 1014,
      "transaction_type": "wire_in",
      "value_date": "2026-05-11",
      "wallet_balance_after": 69205
    },
    "410207-15": {
      "account_id": 410207,
      "booked_at": "2026-05-10T13:58:00Z",
      "channel": "GLOBAL_BANKING",
      "description": "Cash load to ILS wallet",
      "direction": "credit",
      "fee_amount": 0,
      "fx_rate": 1,
      "reference": "FXREF4102071015",
      "related_account_id": 0,
      "source_amount": 3052,
      "source_currency": "ILS",
      "status": "BOOKED",
      "target_amount": 3052,
      "target_currency": "ILS",
      "transaction_id": "FXW-410207-1015",
      "transaction_sequence": 1015,
      "transaction_type": "cash_load",
      "value_date": "2026-05-10",
      "wallet_balance_after": 69164
    },
    "410207-16": {
      "account_id": 410207,
      "booked_at": "2026-05-09T14:15:00Z",
      "channel": "GLOBAL_BANKING",
      "description": "ILS to EUR conversion",
      "direction": "debit",
      "fee_amount": 19.75,
      "fx_rate": 0.24204,
      "reference": "FXREF4102071016",
      "related_account_id": 0,
      "source_amount": 4725,
      "source_currency": "ILS",
      "status": "BOOKED",
      "target_amount": 1131.75,
      "target_currency": "EUR",
      "transaction_id": "FXW-410207-1016",
      "transaction_sequence": 1016,
      "transaction_type": "fx_buy_eur",
      "value_date": "2026-05-09",
      "wallet_balance_after": 69937.5
    },
    "410207-17": {
      "account_id": 410207,
      "booked_at": "2026-05-08T15:32:00Z",
      "channel": "GLOBAL_BANKING",
      "description": "ILS to USD conversion",
      "direction": "debit",
      "fee_amount": 22.8,
      "fx_rate": 0.27251,
      "reference": "FXREF4102071017",
      "related_account_id": 0,
      "source_amount": 5648,
      "source_currency": "ILS",
      "status": "BOOKED",
      "target_amount": 1525.6,
      "target_currency": "USD",
      "transaction_id": "FXW-410207-1017",
      "transaction_sequence": 1017,
      "transaction_type": "fx_buy_usd",
      "value_date": "2026-05-08",
      "wallet_balance_after": 69924
    },
    "410207-18": {
      "account_id": 410207,
      "booked_at": "2026-05-07T16:49:00Z",
      "channel": "GLOBAL_BANKING",
      "description": "Card purchase abroad",
      "direction": "debit",
      "fee_amount": 0,
      "fx_rate": 1,
      "reference": "FXREF4102071018",
      "related_account_id": 0,
      "source_amount": 231,
      "source_currency": "EUR",
      "status": "BOOKED",
      "target_amount": 231,
      "target_currency": "EUR",
      "transaction_id": "FXW-410207-1018",
      "transaction_sequence": 1018,
      "transaction_type": "international_card_purchase",
      "value_date": "2026-05-07",
      "wallet_balance_after": 67726
    },
    "410207-19": {
      "account_id": 410207,
      "booked_at": "2026-05-06T11:06:00Z",
      "channel": "GLOBAL_BANKING",
      "description": "Incoming foreign currency wire",
      "direction": "credit",
      "fee_amount": 0,
      "fx_rate": 1,
      "reference": "FXREF4102071019",
      "related_account_id": 0,
      "source_amount": 1466,
      "source_currency": "USD",
      "status": "BOOKED",
      "target_amount": 1466,
      "target_currency": "USD",
      "transaction_id": "FXW-410207-1019",
      "transaction_sequence": 1019,
      "transaction_type": "wire_in",
      "value_date": "2026-05-06",
      "wallet_balance_after": 69630
    },
    "410207-2": {
      "account_id": 410207,
      "booked_at": "2026-05-23T12:17:00Z",
      "channel": "GLOBAL_BANKING",
      "description": "ILS to USD conversion",
      "direction": "debit",
      "fee_amount": 18.3,
      "fx_rate": 0.27131,
      "reference": "FXREF4102071002",
      "related_account_id": 0,
      "source_amount": 5228,
      "source_currency": "ILS",
      "status": "BOOKED",
      "target_amount": 1417.6,
      "target_currency": "USD",
      "transaction_id": "FXW-410207-1002",
      "transaction_sequence": 1002,
      "transaction_type": "fx_buy_usd",
      "value_date": "2026-05-23",
      "wallet_balance_after": 68214
    },
    "410207-20": {
      "account_id": 410207,
      "booked_at": "2026-05-05T12:23:00Z",
      "channel": "GLOBAL_BANKING",
      "description": "Cash load to ILS wallet",
      "direction": "credit",
      "fee_amount": 0,
      "fx_rate": 1,
      "reference": "FXREF4102071020",
      "related_account_id": 0,
      "source_amount": 3142,
      "source_currency": "ILS",
      "status": "BOOKED",
      "target_amount": 3142,
      "target_currency": "ILS",
      "transaction_id": "FXW-410207-1020",
      "transaction_sequence": 1020,
      "transaction_type": "cash_load",
      "value_date": "2026-05-05",
      "wallet_balance_after": 69544
    },
    "410207-3": {
      "account_id": 410207,
      "booked_at": "2026-05-22T13:34:00Z",
      "channel": "GLOBAL_BANKING",
      "description": "Card purchase abroad",
      "direction": "debit",
      "fee_amount": 0,
      "fx_rate": 1,
      "reference": "FXREF4102071003",
      "related_account_id": 0,
      "source_amount": 186,
      "source_currency": "EUR",
      "status": "BOOKED",
      "target_amount": 186,
      "target_currency": "EUR",
      "transaction_id": "FXW-410207-1003",
      "transaction_sequence": 1003,
      "transaction_type": "international_card_purchase",
      "value_date": "2026-05-22",
      "wallet_balance_after": 68056
    },
    "410207-4": {
      "account_id": 410207,
      "booked_at": "2026-05-21T14:51:00Z",
      "channel": "GLOBAL_BANKING",
      "description": "Incoming foreign currency wire",
      "direction": "credit",
      "fee_amount": 0,
      "fx_rate": 1,
      "reference": "FXREF4102071004",
      "related_account_id": 0,
      "source_amount": 1286,
      "source_currency": "USD",
      "status": "BOOKED",
      "target_amount": 1286,
      "target_currency": "USD",
      "transaction_id": "FXW-410207-1004",
      "transaction_sequence": 1004,
      "transaction_type": "wire_in",
      "value_date": "2026-05-21",
      "wallet_balance_after": 68355
    },
    "410207-5": {
      "account_id": 410207,
      "booked_at": "2026-05-20T15:08:00Z",
      "channel": "GLOBAL_BANKING",
      "description": "Cash load to ILS wallet",
      "direction": "credit",
      "fee_amount": 0,
      "fx_rate": 1,
      "reference": "FXREF4102071005",
      "related_account_id": 0,
      "source_amount": 2872,
      "source_currency": "ILS",
      "status": "BOOKED",
      "target_amount": 2872,
      "target_currency": "ILS",
      "transaction_id": "FXW-410207-1005",
      "transaction_sequence": 1005,
      "transaction_type": "cash_load",
      "value_date": "2026-05-20",
      "wallet_balance_after": 68404
    },
    "410207-6": {
      "account_id": 410207,
      "booked_at": "2026-05-19T16:25:00Z",
      "channel": "GLOBAL_BANKING",
      "description": "ILS to EUR conversion",
      "direction": "debit",
      "fee_amount": 17.25,
      "fx_rate": 0.24104,
      "reference": "FXREF4102071006",
      "related_account_id": 0,
      "source_amount": 4375,
      "source_currency": "ILS",
      "status": "BOOKED",
      "target_amount": 1050.75,
      "target_currency": "EUR",
      "transaction_id": "FXW-410207-1006",
      "transaction_sequence": 1006,
      "transaction_type": "fx_buy_eur",
      "value_date": "2026-05-19",
      "wallet_balance_after": 68712.5
    },
    "410207-7": {
      "account_id": 410207,
      "booked_at": "2026-05-18T11:42:00Z",
      "channel": "GLOBAL_BANKING",
      "description": "ILS to USD conversion",
      "direction": "debit",
      "fee_amount": 19.8,
      "fx_rate": 0.27171,
      "reference": "FXREF4102071007",
      "related_account_id": 0,
      "source_amount": 5368,
      "source_currency": "ILS",
      "status": "BOOKED",
      "target_amount": 1453.6,
      "target_currency": "USD",
      "transaction_id": "FXW-410207-1007",
      "transaction_sequence": 1007,
      "transaction_type": "fx_buy_usd",
      "value_date": "2026-05-18",
      "wallet_balance_after": 68784
    },
    "410207-8": {
      "account_id": 410207,
      "booked_at": "2026-05-17T12:59:00Z",
      "channel": "GLOBAL_BANKING",
      "description": "Card purchase abroad",
      "direction": "debit",
      "fee_amount": 0,
      "fx_rate": 1,
      "reference": "FXREF4102071008",
      "related_account_id": 0,
      "source_amount": 201,
      "source_currency": "EUR",
      "status": "BOOKED",
      "target_amount": 201,
      "target_currency": "EUR",
      "transaction_id": "FXW-410207-1008",
      "transaction_sequence": 1008,
      "transaction_type": "international_card_purchase",
      "value_date": "2026-05-17",
      "wallet_balance_after": 67946
    },
    "410207-9": {
      "account_id": 410207,
      "booked_at": "2026-05-16T13:16:00Z",
      "channel": "GLOBAL_BANKING",
      "description": "Incoming foreign currency wire",
      "direction": "credit",
      "fee_amount": 0,
      "fx_rate": 1,
      "reference": "FXREF4102071009",
      "related_account_id": 0,
      "source_amount": 1346,
      "source_currency": "USD",
      "status": "BOOKED",
      "target_amount": 1346,
      "target_currency": "USD",
      "transaction_id": "FXW-410207-1009",
      "transaction_sequence": 1009,
      "transaction_type": "wire_in",
      "value_date": "2026-05-16",
      "wallet_balance_after": 68780
    }
  },
  "investment_accounts": {
    "410203": {
      "account_id": 410203,
      "account_style": "Growth",
      "advisor_name": "Mia Thompson",
      "cash_position": 28450.4,
      "holdings": [
        {
          "asset_class": "ETF",
          "market_price": 32.45,
          "market_value": 26609,
          "symbol": "EISL",
          "units": 820
        },
        {
          "asset_class": "Equity",
          "market_price": 214.38,
          "market_value": 33228.9,
          "symbol": "AAPL",
          "units": 155
        },
        {
          "asset_class": "ETF",
          "market_price": 62.11,
          "market_value": 69556.26,
          "symbol": "VXUS",
          "units": 1120.5
        }
      ],
      "management_fee_pct": 0.65,
      "portfolio_value": 386420.5,
      "product_id": "INV-410203",
      "realized_pnl_ytd": 18420.44,
      "risk_level": "Moderate",
      "unrealized_pnl": 63210.19
    },
    "410206": {
      "account_id": 410206,
      "account_style": "Balanced Income",
      "advisor_name": "Julian Brooks",
      "cash_position": 96220.4,
      "holdings": [
        {
          "asset_class": "ETF",
          "market_price": 79.33,
          "market_value": 95989.3,
          "symbol": "SCHD",
          "units": 1210
        },
        {
          "asset_class": "Equity",
          "market_price": 428.4,
          "market_value": 106243.2,
          "symbol": "MSFT",
          "units": 248
        },
        {
          "asset_class": "Bond ETF",
          "market_price": 72.88,
          "market_value": 132648.89,
          "symbol": "BND",
          "units": 1820.1
        }
      ],
      "management_fee_pct": 0.55,
      "portfolio_value": 1285420.88,
      "product_id": "INV-410206",
      "realized_pnl_ytd": 58420.75,
      "risk_level": "Balanced",
      "unrealized_pnl": 142104.66
    }
  },
  "investment_transactions": {
    "410203-1": {
      "account_id": 410203,
      "booked_at": "2026-05-24T13:00:00Z",
      "cash_balance_after": 26200,
      "currency": "ILS",
      "description": "ETF purchase",
      "direction": "debit",
      "fees": 15,
      "gross_amount": 583.2,
      "instrument_symbol": "EISL",
      "net_amount": 568.2,
      "price_per_unit": 32.4,
      "reference": "INVREF4102031001",
      "status": "BOOKED",
      "transaction_id": "INV-410203-1001",
      "transaction_sequence": 1001,
      "transaction_type": "buy",
      "units": 18,
      "value_date": "2026-05-24"
    },
    "410203-10": {
      "account_id": 410203,
      "booked_at": "2026-05-15T17:21:00Z",
      "cash_balance_after": 27334,
      "currency": "ILS",
      "description": "Bond coupon credit",
      "direction": "credit",
      "fees": 0,
      "gross_amount": 0,
      "instrument_symbol": "BND",
      "net_amount": 0,
      "price_per_unit": 0,
      "reference": "INVREF4102031010",
      "status": "BOOKED",
      "transaction_id": "INV-410203-1010",
      "transaction_sequence": 1010,
      "transaction_type": "coupon",
      "units": 0,
      "value_date": "2026-05-15"
    },
    "410203-11": {
      "account_id": 410203,
      "booked_at": "2026-05-14T13:30:00Z",
      "cash_balance_after": 22000,
      "currency": "ILS",
      "description": "ETF purchase",
      "direction": "debit",
      "fees": 20,
      "gross_amount": 674.45,
      "instrument_symbol": "EISL",
      "net_amount": 654.45,
      "price_per_unit": 32.9,
      "reference": "INVREF4102031011",
      "status": "BOOKED",
      "transaction_id": "INV-410203-1011",
      "transaction_sequence": 1011,
      "transaction_type": "buy",
      "units": 20.5,
      "value_date": "2026-05-14"
    },
    "410203-12": {
      "account_id": 410203,
      "booked_at": "2026-05-13T14:39:00Z",
      "cash_balance_after": 28510,
      "currency": "ILS",
      "description": "Dividend credit",
      "direction": "credit",
      "fees": 0,
      "gross_amount": 0,
      "instrument_symbol": "SCHD",
      "net_amount": 0,
      "price_per_unit": 0,
      "reference": "INVREF4102031012",
      "status": "BOOKED",
      "transaction_id": "INV-410203-1012",
      "transaction_sequence": 1012,
      "transaction_type": "dividend",
      "units": 0,
      "value_date": "2026-05-13"
    },
    "410203-13": {
      "account_id": 410203,
      "booked_at": "2026-05-12T15:48:00Z",
      "cash_balance_after": 32680,
      "currency": "ILS",
      "description": "Equity sale",
      "direction": "credit",
      "fees": 22.8,
      "gross_amount": 1563.84,
      "instrument_symbol": "AAPL",
      "net_amount": 1541.04,
      "price_per_unit": 217.2,
      "reference": "INVREF4102031013",
      "status": "BOOKED",
      "transaction_id": "INV-410203-1013",
      "transaction_sequence": 1013,
      "transaction_type": "sell",
      "units": 7.2,
      "value_date": "2026-05-12"
    },
    "410203-14": {
      "account_id": 410203,
      "booked_at": "2026-05-11T16:57:00Z",
      "cash_balance_after": 25134,
      "currency": "ILS",
      "description": "Portfolio management fee",
      "direction": "debit",
      "fees": 91.75,
      "gross_amount": 0,
      "instrument_symbol": "FEE",
      "net_amount": -91.75,
      "price_per_unit": 0,
      "reference": "INVREF4102031014",
      "status": "BOOKED",
      "transaction_id": "INV-410203-1014",
      "transaction_sequence": 1014,
      "transaction_type": "management_fee",
      "units": 0,
      "value_date": "2026-05-11"
    },
    "410203-15": {
      "account_id": 410203,
      "booked_at": "2026-05-10T17:06:00Z",
      "cash_balance_after": 27964,
      "currency": "ILS",
      "description": "Bond coupon credit",
      "direction": "credit",
      "fees": 0,
      "gross_amount": 0,
      "instrument_symbol": "BND",
      "net_amount": 0,
      "price_per_unit": 0,
      "reference": "INVREF4102031015",
      "status": "BOOKED",
      "transaction_id": "INV-410203-1015",
      "transaction_sequence": 1015,
      "transaction_type": "coupon",
      "units": 0,
      "value_date": "2026-05-10"
    },
    "410203-16": {
      "account_id": 410203,
      "booked_at": "2026-05-09T13:15:00Z",
      "cash_balance_after": 19900,
      "currency": "ILS",
      "description": "ETF purchase",
      "direction": "debit",
      "fees": 22.5,
      "gross_amount": 721.0125,
      "instrument_symbol": "EISL",
      "net_amount": 698.5125,
      "price_per_unit": 33.15,
      "reference": "INVREF4102031016",
      "status": "BOOKED",
      "transaction_id": "INV-410203-1016",
      "transaction_sequence": 1016,
      "transaction_type": "buy",
      "units": 21.75,
      "value_date": "2026-05-09"
    },
    "410203-17": {
      "account_id": 410203,
      "booked_at": "2026-05-08T14:24:00Z",
      "cash_balance_after": 29560,
      "currency": "ILS",
      "description": "Dividend credit",
      "direction": "credit",
      "fees": 0,
      "gross_amount": 0,
      "instrument_symbol": "SCHD",
      "net_amount": 0,
      "price_per_unit": 0,
      "reference": "INVREF4102031017",
      "status": "BOOKED",
      "transaction_id": "INV-410203-1017",
      "transaction_sequence": 1017,
      "transaction_type": "dividend",
      "units": 0,
      "value_date": "2026-05-08"
    },
    "410203-18": {
      "account_id": 410203,
      "booked_at": "2026-05-07T15:33:00Z",
      "cash_balance_after": 35380,
      "currency": "ILS",
      "description": "Equity sale",
      "direction": "credit",
      "fees": 24.8,
      "gross_amount": 1682.065,
      "instrument_symbol": "AAPL",
      "net_amount": 1657.265,
      "price_per_unit": 218.45,
      "reference": "INVREF4102031018",
      "status": "BOOKED",
      "transaction_id": "INV-410203-1018",
      "transaction_sequence": 1018,
      "transaction_type": "sell",
      "units": 7.7,
      "value_date": "2026-05-07"
    },
    "410203-19": {
      "account_id": 410203,
      "booked_at": "2026-05-06T16:42:00Z",
      "cash_balance_after": 24724,
      "currency": "ILS",
      "description": "Portfolio management fee",
      "direction": "debit",
      "fees": 95.5,
      "gross_amount": 0,
      "instrument_symbol": "FEE",
      "net_amount": -95.5,
      "price_per_unit": 0,
      "reference": "INVREF4102031019",
      "status": "BOOKED",
      "transaction_id": "INV-410203-1019",
      "transaction_sequence": 1019,
      "transaction_type": "management_fee",
      "units": 0,
      "value_date": "2026-05-06"
    },
    "410203-2": {
      "account_id": 410203,
      "booked_at": "2026-05-23T14:09:00Z",
      "cash_balance_after": 26410,
      "currency": "ILS",
      "description": "Dividend credit",
      "direction": "credit",
      "fees": 0,
      "gross_amount": 0,
      "instrument_symbol": "SCHD",
      "net_amount": 0,
      "price_per_unit": 0,
      "reference": "INVREF4102031002",
      "status": "BOOKED",
      "transaction_id": "INV-410203-1002",
      "transaction_sequence": 1002,
      "transaction_type": "dividend",
      "units": 0,
      "value_date": "2026-05-23"
    },
    "410203-20": {
      "account_id": 410203,
      "booked_at": "2026-05-05T17:51:00Z",
      "cash_balance_after": 28594,
      "currency": "ILS",
      "description": "Bond coupon credit",
      "direction": "credit",
      "fees": 0,
      "gross_amount": 0,
      "instrument_symbol": "BND",
      "net_amount": 0,
      "price_per_unit": 0,
      "reference": "INVREF4102031020",
      "status": "BOOKED",
      "transaction_id": "INV-410203-1020",
      "transaction_sequence": 1020,
      "transaction_type": "coupon",
      "units": 0,
      "value_date": "2026-05-05"
    },
    "410203-3": {
      "account_id": 410203,
      "booked_at": "2026-05-22T15:18:00Z",
      "cash_balance_after": 27280,
      "currency": "ILS",
      "description": "Equity sale",
      "direction": "credit",
      "fees": 18.8,
      "gross_amount": 1331.14,
      "instrument_symbol": "AAPL",
      "net_amount": 1312.34,
      "price_per_unit": 214.7,
      "reference": "INVREF4102031003",
      "status": "BOOKED",
      "transaction_id": "INV-410203-1003",
      "transaction_sequence": 1003,
      "transaction_type": "sell",
      "units": 6.2,
      "value_date": "2026-05-22"
    },
    "410203-4": {
      "account_id": 410203,
      "booked_at": "2026-05-21T16:27:00Z",
      "cash_balance_after": 25954,
      "currency": "ILS",
      "description": "Portfolio management fee",
      "direction": "debit",
      "fees": 84.25,
      "gross_amount": 0,
      "instrument_symbol": "FEE",
      "net_amount": -84.25,
      "price_per_unit": 0,
      "reference": "INVREF4102031004",
      "status": "BOOKED",
      "transaction_id": "INV-410203-1004",
      "transaction_sequence": 1004,
      "transaction_type": "management_fee",
      "units": 0,
      "value_date": "2026-05-21"
    },
    "410203-5": {
      "account_id": 410203,
      "booked_at": "2026-05-20T17:36:00Z",
      "cash_balance_after": 26704,
      "currency": "ILS",
      "description": "Bond coupon credit",
      "direction": "credit",
      "fees": 0,
      "gross_amount": 0,
      "instrument_symbol": "BND",
      "net_amount": 0,
      "price_per_unit": 0,
      "reference": "INVREF4102031005",
      "status": "BOOKED",
      "transaction_id": "INV-410203-1005",
      "transaction_sequence": 1005,
      "transaction_type": "coupon",
      "units": 0,
      "value_date": "2026-05-20"
    },
    "410203-6": {
      "account_id": 410203,
      "booked_at": "2026-05-19T13:45:00Z",
      "cash_balance_after": 24100,
      "currency": "ILS",
      "description": "ETF purchase",
      "direction": "debit",
      "fees": 17.5,
      "gross_amount": 628.5125,
      "instrument_symbol": "EISL",
      "net_amount": 611.0125,
      "price_per_unit": 32.65,
      "reference": "INVREF4102031006",
      "status": "BOOKED",
      "transaction_id": "INV-410203-1006",
      "transaction_sequence": 1006,
      "transaction_type": "buy",
      "units": 19.25,
      "value_date": "2026-05-19"
    },
    "410203-7": {
      "account_id": 410203,
      "booked_at": "2026-05-18T14:54:00Z",
      "cash_balance_after": 27460,
      "currency": "ILS",
      "description": "Dividend credit",
      "direction": "credit",
      "fees": 0,
      "gross_amount": 0,
      "instrument_symbol": "SCHD",
      "net_amount": 0,
      "price_per_unit": 0,
      "reference": "INVREF4102031007",
      "status": "BOOKED",
      "transaction_id": "INV-410203-1007",
      "transaction_sequence": 1007,
      "transaction_type": "dividend",
      "units": 0,
      "value_date": "2026-05-18"
    },
    "410203-8": {
      "account_id": 410203,
      "booked_at": "2026-05-17T15:03:00Z",
      "cash_balance_after": 29980,
      "currency": "ILS",
      "description": "Equity sale",
      "direction": "credit",
      "fees": 20.8,
      "gross_amount": 1446.865,
      "instrument_symbol": "AAPL",
      "net_amount": 1426.065,
      "price_per_unit": 215.95,
      "reference": "INVREF4102031008",
      "status": "BOOKED",
      "transaction_id": "INV-410203-1008",
      "transaction_sequence": 1008,
      "transaction_type": "sell",
      "units": 6.7,
      "value_date": "2026-05-17"
    },
    "410203-9": {
      "account_id": 410203,
      "booked_at": "2026-05-16T16:12:00Z",
      "cash_balance_after": 25544,
      "currency": "ILS",
      "description": "Portfolio management fee",
      "direction": "debit",
      "fees": 88,
      "gross_amount": 0,
      "instrument_symbol": "FEE",
      "net_amount": -88,
      "price_per_unit": 0,
      "reference": "INVREF4102031009",
      "status": "BOOKED",
      "transaction_id": "INV-410203-1009",
      "transaction_sequence": 1009,
      "transaction_type": "management_fee",
      "units": 0,
      "value_date": "2026-05-16"
    },
    "410206-1": {
      "account_id": 410206,
      "booked_at": "2026-05-24T13:00:00Z",
      "cash_balance_after": 95400,
      "currency": "ILS",
      "description": "ETF purchase",
      "direction": "debit",
      "fees": 15,
      "gross_amount": 583.2,
      "instrument_symbol": "EISL",
      "net_amount": 568.2,
      "price_per_unit": 32.4,
      "reference": "INVREF4102061001",
      "status": "BOOKED",
      "transaction_id": "INV-410206-1001",
      "transaction_sequence": 1001,
      "transaction_type": "buy",
      "units": 18,
      "value_date": "2026-05-24"
    },
    "410206-10": {
      "account_id": 410206,
      "booked_at": "2026-05-15T17:21:00Z",
      "cash_balance_after": 96534,
      "currency": "ILS",
      "description": "Bond coupon credit",
      "direction": "credit",
      "fees": 0,
      "gross_amount": 0,
      "instrument_symbol": "BND",
      "net_amount": 0,
      "price_per_unit": 0,
      "reference": "INVREF4102061010",
      "status": "BOOKED",
      "transaction_id": "INV-410206-1010",
      "transaction_sequence": 1010,
      "transaction_type": "coupon",
      "units": 0,
      "value_date": "2026-05-15"
    },
    "410206-11": {
      "account_id": 410206,
      "booked_at": "2026-05-14T13:30:00Z",
      "cash_balance_after": 91200,
      "currency": "ILS",
      "description": "ETF purchase",
      "direction": "debit",
      "fees": 20,
      "gross_amount": 674.45,
      "instrument_symbol": "EISL",
      "net_amount": 654.45,
      "price_per_unit": 32.9,
      "reference": "INVREF4102061011",
      "status": "BOOKED",
      "transaction_id": "INV-410206-1011",
      "transaction_sequence": 1011,
      "transaction_type": "buy",
      "units": 20.5,
      "value_date": "2026-05-14"
    },
    "410206-12": {
      "account_id": 410206,
      "booked_at": "2026-05-13T14:39:00Z",
      "cash_balance_after": 97710,
      "currency": "ILS",
      "description": "Dividend credit",
      "direction": "credit",
      "fees": 0,
      "gross_amount": 0,
      "instrument_symbol": "SCHD",
      "net_amount": 0,
      "price_per_unit": 0,
      "reference": "INVREF4102061012",
      "status": "BOOKED",
      "transaction_id": "INV-410206-1012",
      "transaction_sequence": 1012,
      "transaction_type": "dividend",
      "units": 0,
      "value_date": "2026-05-13"
    },
    "410206-13": {
      "account_id": 410206,
      "booked_at": "2026-05-12T15:48:00Z",
      "cash_balance_after": 101880,
      "currency": "ILS",
      "description": "Equity sale",
      "direction": "credit",
      "fees": 22.8,
      "gross_amount": 1563.84,
      "instrument_symbol": "AAPL",
      "net_amount": 1541.04,
      "price_per_unit": 217.2,
      "reference": "INVREF4102061013",
      "status": "BOOKED",
      "transaction_id": "INV-410206-1013",
      "transaction_sequence": 1013,
      "transaction_type": "sell",
      "units": 7.2,
      "value_date": "2026-05-12"
    },
    "410206-14": {
      "account_id": 410206,
      "booked_at": "2026-05-11T16:57:00Z",
      "cash_balance_after": 94334,
      "currency": "ILS",
      "description": "Portfolio management fee",
      "direction": "debit",
      "fees": 91.75,
      "gross_amount": 0,
      "instrument_symbol": "FEE",
      "net_amount": -91.75,
      "price_per_unit": 0,
      "reference": "INVREF4102061014",
      "status": "BOOKED",
      "transaction_id": "INV-410206-1014",
      "transaction_sequence": 1014,
      "transaction_type": "management_fee",
      "units": 0,
      "value_date": "2026-05-11"
    },
    "410206-15": {
      "account_id": 410206,
      "booked_at": "2026-05-10T17:06:00Z",
      "cash_balance_after": 97164,
      "currency": "ILS",
      "description": "Bond coupon credit",
      "direction": "credit",
      "fees": 0,
      "gross_amount": 0,
      "instrument_symbol": "BND",
      "net_amount": 0,
      "price_per_unit": 0,
      "reference": "INVREF4102061015",
      "status": "BOOKED",
      "transaction_id": "INV-410206-1015",
      "transaction_sequence": 1015,
      "transaction_type": "coupon",
      "units": 0,
      "value_date": "2026-05-10"
    },
    "410206-16": {
      "account_id": 410206,
      "booked_at": "2026-05-09T13:15:00Z",
      "cash_balance_after": 89100,
      "currency": "ILS",
      "description": "ETF purchase",
      "direction": "debit",
      "fees": 22.5,
      "gross_amount": 721.0125,
      "instrument_symbol": "EISL",
      "net_amount": 698.5125,
      "price_per_unit": 33.15,
      "reference": "INVREF4102061016",
      "status": "BOOKED",
      "transaction_id": "INV-410206-1016",
      "transaction_sequence": 1016,
      "transaction_type": "buy",
      "units": 21.75,
      "value_date": "2026-05-09"
    },
    "410206-17": {
      "account_id": 410206,
      "booked_at": "2026-05-08T14:24:00Z",
      "cash_balance_after": 98760,
      "currency": "ILS",
      "description": "Dividend credit",
      "direction": "credit",
      "fees": 0,
      "gross_amount": 0,
      "instrument_symbol": "SCHD",
      "net_amount": 0,
      "price_per_unit": 0,
      "reference": "INVREF4102061017",
      "status": "BOOKED",
      "transaction_id": "INV-410206-1017",
      "transaction_sequence": 1017,
      "transaction_type": "dividend",
      "units": 0,
      "value_date": "2026-05-08"
    },
    "410206-18": {
      "account_id": 410206,
      "booked_at": "2026-05-07T15:33:00Z",
      "cash_balance_after": 104580,
      "currency": "ILS",
      "description": "Equity sale",
      "direction": "credit",
      "fees": 24.8,
      "gross_amount": 1682.065,
      "instrument_symbol": "AAPL",
      "net_amount": 1657.265,
      "price_per_unit": 218.45,
      "reference": "INVREF4102061018",
      "status": "BOOKED",
      "transaction_id": "INV-410206-1018",
      "transaction_sequence": 1018,
      "transaction_type": "sell",
      "units": 7.7,
      "value_date": "2026-05-07"
    },
    "410206-19": {
      "account_id": 410206,
      "booked_at": "2026-05-06T16:42:00Z",
      "cash_balance_after": 93924,
      "currency": "ILS",
      "description": "Portfolio management fee",
      "direction": "debit",
      "fees": 95.5,
      "gross_amount": 0,
      "instrument_symbol": "FEE",
      "net_amount": -95.5,
      "price_per_unit": 0,
      "reference": "INVREF4102061019",
      "status": "BOOKED",
      "transaction_id": "INV-410206-1019",
      "transaction_sequence": 1019,
      "transaction_type": "management_fee",
      "units": 0,
      "value_date": "2026-05-06"
    },
    "410206-2": {
      "account_id": 410206,
      "booked_at": "2026-05-23T14:09:00Z",
      "cash_balance_after": 95610,
      "currency": "ILS",
      "description": "Dividend credit",
      "direction": "credit",
      "fees": 0,
      "gross_amount": 0,
      "instrument_symbol": "SCHD",
      "net_amount": 0,
      "price_per_unit": 0,
      "reference": "INVREF4102061002",
      "status": "BOOKED",
      "transaction_id": "INV-410206-1002",
      "transaction_sequence": 1002,
      "transaction_type": "dividend",
      "units": 0,
      "value_date": "2026-05-23"
    },
    "410206-20": {
      "account_id": 410206,
      "booked_at": "2026-05-05T17:51:00Z",
      "cash_balance_after": 97794,
      "currency": "ILS",
      "description": "Bond coupon credit",
      "direction": "credit",
      "fees": 0,
      "gross_amount": 0,
      "instrument_symbol": "BND",
      "net_amount": 0,
      "price_per_unit": 0,
      "reference": "INVREF4102061020",
      "status": "BOOKED",
      "transaction_id": "INV-410206-1020",
      "transaction_sequence": 1020,
      "transaction_type": "coupon",
      "units": 0,
      "value_date": "2026-05-05"
    },
    "410206-3": {
      "account_id": 410206,
      "booked_at": "2026-05-22T15:18:00Z",
      "cash_balance_after": 96480,
      "currency": "ILS",
      "description": "Equity sale",
      "direction": "credit",
      "fees": 18.8,
      "gross_amount": 1331.14,
      "instrument_symbol": "AAPL",
      "net_amount": 1312.34,
      "price_per_unit": 214.7,
      "reference": "INVREF4102061003",
      "status": "BOOKED",
      "transaction_id": "INV-410206-1003",
      "transaction_sequence": 1003,
      "transaction_type": "sell",
      "units": 6.2,
      "value_date": "2026-05-22"
    },
    "410206-4": {
      "account_id": 410206,
      "booked_at": "2026-05-21T16:27:00Z",
      "cash_balance_after": 95154,
      "currency": "ILS",
      "description": "Portfolio management fee",
      "direction": "debit",
      "fees": 84.25,
      "gross_amount": 0,
      "instrument_symbol": "FEE",
      "net_amount": -84.25,
      "price_per_unit": 0,
      "reference": "INVREF4102061004",
      "status": "BOOKED",
      "transaction_id": "INV-410206-1004",
      "transaction_sequence": 1004,
      "transaction_type": "management_fee",
      "units": 0,
      "value_date": "2026-05-21"
    },
    "410206-5": {
      "account_id": 410206,
      "booked_at": "2026-05-20T17:36:00Z",
      "cash_balance_after": 95904,
      "currency": "ILS",
      "description": "Bond coupon credit",
      "direction": "credit",
      "fees": 0,
      "gross_amount": 0,
      "instrument_symbol": "BND",
      "net_amount": 0,
      "price_per_unit": 0,
      "reference": "INVREF4102061005",
      "status": "BOOKED",
      "transaction_id": "INV-410206-1005",
      "transaction_sequence": 1005,
      "transaction_type": "coupon",
      "units": 0,
      "value_date": "2026-05-20"
    },
    "410206-6": {
      "account_id": 410206,
      "booked_at": "2026-05-19T13:45:00Z",
      "cash_balance_after": 93300,
      "currency": "ILS",
      "description": "ETF purchase",
      "direction": "debit",
      "fees": 17.5,
      "gross_amount": 628.5125,
      "instrument_symbol": "EISL",
      "net_amount": 611.0125,
      "price_per_unit": 32.65,
      "reference": "INVREF4102061006",
      "status": "BOOKED",
      "transaction_id": "INV-410206-1006",
      "transaction_sequence": 1006,
      "transaction_type": "buy",
      "units": 19.25,
      "value_date": "2026-05-19"
    },
    "410206-7": {
      "account_id": 410206,
      "booked_at": "2026-05-18T14:54:00Z",
      "cash_balance_after": 96660,
      "currency": "ILS",
      "description": "Dividend credit",
      "direction": "credit",
      "fees": 0,
      "gross_amount": 0,
      "instrument_symbol": "SCHD",
      "net_amount": 0,
      "price_per_unit": 0,
      "reference": "INVREF4102061007",
      "status": "BOOKED",
      "transaction_id": "INV-410206-1007",
      "transaction_sequence": 1007,
      "transaction_type": "dividend",
      "units": 0,
      "value_date": "2026-05-18"
    },
    "410206-8": {
      "account_id": 410206,
      "booked_at": "2026-05-17T15:03:00Z",
      "cash_balance_after": 99180,
      "currency": "ILS",
      "description": "Equity sale",
      "direction": "credit",
      "fees": 20.8,
      "gross_amount": 1446.865,
      "instrument_symbol": "AAPL",
      "net_amount": 1426.065,
      "price_per_unit": 215.95,
      "reference": "INVREF4102061008",
      "status": "BOOKED",
      "transaction_id": "INV-410206-1008",
      "transaction_sequence": 1008,
      "transaction_type": "sell",
      "units": 6.7,
      "value_date": "2026-05-17"
    },
    "410206-9": {
      "account_id": 410206,
      "booked_at": "2026-05-16T16:12:00Z",
      "cash_balance_after": 94744,
      "currency": "ILS",
      "description": "Portfolio management fee",
      "direction": "debit",
      "fees": 88,
      "gross_amount": 0,
      "instrument_symbol": "FEE",
      "net_amount": -88,
      "price_per_unit": 0,
      "reference": "INVREF4102061009",
      "status": "BOOKED",
      "transaction_id": "INV-410206-1009",
      "transaction_sequence": 1009,
      "transaction_type": "management_fee",
      "units": 0,
      "value_date": "2026-05-16"
    }
  },
  "mortgage_accounts": {
    "410204": {
      "account_id": 410204,
      "delinquency_status": "Current",
      "escrow_balance": 18820.75,
      "interest_rate": 4.32,
      "loan_to_value_pct": 58.4,
      "maturity_date": "2047-08-01",
      "monthly_payment": 10840.55,
      "next_payment_date": "2026-06-01",
      "original_principal": 1980000,
      "outstanding_principal": 1412765.4,
      "product_id": "MORT-410204",
      "property_address": {
        "city": "Jerusalem",
        "country": "IL",
        "line1": "19 Palmach Road",
        "postal_code": "9100002",
        "state": "JM"
      },
      "rate_type": "Fixed",
      "term_months": 300
    }
  },
  "mortgage_transactions": {
    "410204-1": {
      "account_id": 410204,
      "amount": 10840.55,
      "booked_at": "2026-05-24T09:00:00Z",
      "channel": "DIRECT_DEBIT",
      "currency": "ILS",
      "description": "Scheduled mortgage payment",
      "escrow_component": 1160,
      "interest_component": 4540.55,
      "principal_component": 5140,
      "reference": "MRTREF4102041001",
      "remaining_principal": 1640000,
      "status": "BOOKED",
      "transaction_id": "MRT-410204-1001",
      "transaction_sequence": 1001,
      "transaction_type": "scheduled_payment",
      "value_date": "2026-05-24"
    },
    "410204-10": {
      "account_id": 410204,
      "amount": 10840.55,
      "booked_at": "2026-05-15T12:39:00Z",
      "channel": "DIRECT_DEBIT",
      "currency": "ILS",
      "description": "Scheduled mortgage payment",
      "escrow_component": 1160,
      "interest_component": 4460.55,
      "principal_component": 5220,
      "reference": "MRTREF4102041010",
      "remaining_principal": 1629065,
      "status": "BOOKED",
      "transaction_id": "MRT-410204-1010",
      "transaction_sequence": 1010,
      "transaction_type": "scheduled_payment",
      "value_date": "2026-05-15"
    },
    "410204-11": {
      "account_id": 410204,
      "amount": 10840.55,
      "booked_at": "2026-05-14T13:50:00Z",
      "channel": "DIRECT_DEBIT",
      "currency": "ILS",
      "description": "Scheduled mortgage payment",
      "escrow_component": 1160,
      "interest_component": 4540.55,
      "principal_component": 5140,
      "reference": "MRTREF4102041011",
      "remaining_principal": 1627850,
      "status": "BOOKED",
      "transaction_id": "MRT-410204-1011",
      "transaction_sequence": 1011,
      "transaction_type": "scheduled_payment",
      "value_date": "2026-05-14"
    },
    "410204-12": {
      "account_id": 410204,
      "amount": 10840.55,
      "booked_at": "2026-05-13T14:01:00Z",
      "channel": "DIRECT_DEBIT",
      "currency": "ILS",
      "description": "Scheduled mortgage payment",
      "escrow_component": 1160,
      "interest_component": 4498.55,
      "principal_component": 5182,
      "reference": "MRTREF4102041012",
      "remaining_principal": 1626635,
      "status": "BOOKED",
      "transaction_id": "MRT-410204-1012",
      "transaction_sequence": 1012,
      "transaction_type": "scheduled_payment",
      "value_date": "2026-05-13"
    },
    "410204-13": {
      "account_id": 410204,
      "amount": 2820,
      "booked_at": "2026-05-12T09:12:00Z",
      "channel": "ONLINE_BANKING",
      "currency": "ILS",
      "description": "Extra principal reduction",
      "escrow_component": 0,
      "interest_component": 0,
      "principal_component": 2400,
      "reference": "MRTREF4102041013",
      "remaining_principal": 1625420,
      "status": "BOOKED",
      "transaction_id": "MRT-410204-1013",
      "transaction_sequence": 1013,
      "transaction_type": "extra_principal_payment",
      "value_date": "2026-05-12"
    },
    "410204-14": {
      "account_id": 410204,
      "amount": 498,
      "booked_at": "2026-05-11T10:23:00Z",
      "channel": "SYSTEM",
      "currency": "ILS",
      "description": "Municipal tax escrow adjustment",
      "escrow_component": 420,
      "interest_component": 0,
      "principal_component": 0,
      "reference": "MRTREF4102041014",
      "remaining_principal": 1624205,
      "status": "BOOKED",
      "transaction_id": "MRT-410204-1014",
      "transaction_sequence": 1014,
      "transaction_type": "escrow_adjustment",
      "value_date": "2026-05-11"
    },
    "410204-15": {
      "account_id": 410204,
      "amount": 10840.55,
      "booked_at": "2026-05-10T11:34:00Z",
      "channel": "DIRECT_DEBIT",
      "currency": "ILS",
      "description": "Scheduled mortgage payment",
      "escrow_component": 1160,
      "interest_component": 4460.55,
      "principal_component": 5220,
      "reference": "MRTREF4102041015",
      "remaining_principal": 1622990,
      "status": "BOOKED",
      "transaction_id": "MRT-410204-1015",
      "transaction_sequence": 1015,
      "transaction_type": "scheduled_payment",
      "value_date": "2026-05-10"
    },
    "410204-16": {
      "account_id": 410204,
      "amount": 10840.55,
      "booked_at": "2026-05-09T12:45:00Z",
      "channel": "DIRECT_DEBIT",
      "currency": "ILS",
      "description": "Scheduled mortgage payment",
      "escrow_component": 1160,
      "interest_component": 4540.55,
      "principal_component": 5140,
      "reference": "MRTREF4102041016",
      "remaining_principal": 1621775,
      "status": "BOOKED",
      "transaction_id": "MRT-410204-1016",
      "transaction_sequence": 1016,
      "transaction_type": "scheduled_payment",
      "value_date": "2026-05-09"
    },
    "410204-17": {
      "account_id": 410204,
      "amount": 10840.55,
      "booked_at": "2026-05-08T13:56:00Z",
      "channel": "DIRECT_DEBIT",
      "currency": "ILS",
      "description": "Scheduled mortgage payment",
      "escrow_component": 1160,
      "interest_component": 4498.55,
      "principal_component": 5182,
      "reference": "MRTREF4102041017",
      "remaining_principal": 1620560,
      "status": "BOOKED",
      "transaction_id": "MRT-410204-1017",
      "transaction_sequence": 1017,
      "transaction_type": "scheduled_payment",
      "value_date": "2026-05-08"
    },
    "410204-18": {
      "account_id": 410204,
      "amount": 2995,
      "booked_at": "2026-05-07T14:07:00Z",
      "channel": "ONLINE_BANKING",
      "currency": "ILS",
      "description": "Extra principal reduction",
      "escrow_component": 0,
      "interest_component": 0,
      "principal_component": 2400,
      "reference": "MRTREF4102041018",
      "remaining_principal": 1619345,
      "status": "BOOKED",
      "transaction_id": "MRT-410204-1018",
      "transaction_sequence": 1018,
      "transaction_type": "extra_principal_payment",
      "value_date": "2026-05-07"
    },
    "410204-19": {
      "account_id": 410204,
      "amount": 528,
      "booked_at": "2026-05-06T09:18:00Z",
      "channel": "SYSTEM",
      "currency": "ILS",
      "description": "Municipal tax escrow adjustment",
      "escrow_component": 420,
      "interest_component": 0,
      "principal_component": 0,
      "reference": "MRTREF4102041019",
      "remaining_principal": 1618130,
      "status": "BOOKED",
      "transaction_id": "MRT-410204-1019",
      "transaction_sequence": 1019,
      "transaction_type": "escrow_adjustment",
      "value_date": "2026-05-06"
    },
    "410204-2": {
      "account_id": 410204,
      "amount": 10840.55,
      "booked_at": "2026-05-23T10:11:00Z",
      "channel": "DIRECT_DEBIT",
      "currency": "ILS",
      "description": "Scheduled mortgage payment",
      "escrow_component": 1160,
      "interest_component": 4498.55,
      "principal_component": 5182,
      "reference": "MRTREF4102041002",
      "remaining_principal": 1638785,
      "status": "BOOKED",
      "transaction_id": "MRT-410204-1002",
      "transaction_sequence": 1002,
      "transaction_type": "scheduled_payment",
      "value_date": "2026-05-23"
    },
    "410204-20": {
      "account_id": 410204,
      "amount": 10840.55,
      "booked_at": "2026-05-05T10:29:00Z",
      "channel": "DIRECT_DEBIT",
      "currency": "ILS",
      "description": "Scheduled mortgage payment",
      "escrow_component": 1160,
      "interest_component": 4460.55,
      "principal_component": 5220,
      "reference": "MRTREF4102041020",
      "remaining_principal": 1616915,
      "status": "BOOKED",
      "transaction_id": "MRT-410204-1020",
      "transaction_sequence": 1020,
      "transaction_type": "scheduled_payment",
      "value_date": "2026-05-05"
    },
    "410204-3": {
      "account_id": 410204,
      "amount": 2470,
      "booked_at": "2026-05-22T11:22:00Z",
      "channel": "ONLINE_BANKING",
      "currency": "ILS",
      "description": "Extra principal reduction",
      "escrow_component": 0,
      "interest_component": 0,
      "principal_component": 2400,
      "reference": "MRTREF4102041003",
      "remaining_principal": 1637570,
      "status": "BOOKED",
      "transaction_id": "MRT-410204-1003",
      "transaction_sequence": 1003,
      "transaction_type": "extra_principal_payment",
      "value_date": "2026-05-22"
    },
    "410204-4": {
      "account_id": 410204,
      "amount": 438,
      "booked_at": "2026-05-21T12:33:00Z",
      "channel": "SYSTEM",
      "currency": "ILS",
      "description": "Municipal tax escrow adjustment",
      "escrow_component": 420,
      "interest_component": 0,
      "principal_component": 0,
      "reference": "MRTREF4102041004",
      "remaining_principal": 1636355,
      "status": "BOOKED",
      "transaction_id": "MRT-410204-1004",
      "transaction_sequence": 1004,
      "transaction_type": "escrow_adjustment",
      "value_date": "2026-05-21"
    },
    "410204-5": {
      "account_id": 410204,
      "amount": 10840.55,
      "booked_at": "2026-05-20T13:44:00Z",
      "channel": "DIRECT_DEBIT",
      "currency": "ILS",
      "description": "Scheduled mortgage payment",
      "escrow_component": 1160,
      "interest_component": 4460.55,
      "principal_component": 5220,
      "reference": "MRTREF4102041005",
      "remaining_principal": 1635140,
      "status": "BOOKED",
      "transaction_id": "MRT-410204-1005",
      "transaction_sequence": 1005,
      "transaction_type": "scheduled_payment",
      "value_date": "2026-05-20"
    },
    "410204-6": {
      "account_id": 410204,
      "amount": 10840.55,
      "booked_at": "2026-05-19T14:55:00Z",
      "channel": "DIRECT_DEBIT",
      "currency": "ILS",
      "description": "Scheduled mortgage payment",
      "escrow_component": 1160,
      "interest_component": 4540.55,
      "principal_component": 5140,
      "reference": "MRTREF4102041006",
      "remaining_principal": 1633925,
      "status": "BOOKED",
      "transaction_id": "MRT-410204-1006",
      "transaction_sequence": 1006,
      "transaction_type": "scheduled_payment",
      "value_date": "2026-05-19"
    },
    "410204-7": {
      "account_id": 410204,
      "amount": 10840.55,
      "booked_at": "2026-05-18T09:06:00Z",
      "channel": "DIRECT_DEBIT",
      "currency": "ILS",
      "description": "Scheduled mortgage payment",
      "escrow_component": 1160,
      "interest_component": 4498.55,
      "principal_component": 5182,
      "reference": "MRTREF4102041007",
      "remaining_principal": 1632710,
      "status": "BOOKED",
      "transaction_id": "MRT-410204-1007",
      "transaction_sequence": 1007,
      "transaction_type": "scheduled_payment",
      "value_date": "2026-05-18"
    },
    "410204-8": {
      "account_id": 410204,
      "amount": 2645,
      "booked_at": "2026-05-17T10:17:00Z",
      "channel": "ONLINE_BANKING",
      "currency": "ILS",
      "description": "Extra principal reduction",
      "escrow_component": 0,
      "interest_component": 0,
      "principal_component": 2400,
      "reference": "MRTREF4102041008",
      "remaining_principal": 1631495,
      "status": "BOOKED",
      "transaction_id": "MRT-410204-1008",
      "transaction_sequence": 1008,
      "transaction_type": "extra_principal_payment",
      "value_date": "2026-05-17"
    },
    "410204-9": {
      "account_id": 410204,
      "amount": 468,
      "booked_at": "2026-05-16T11:28:00Z",
      "channel": "SYSTEM",
      "currency": "ILS",
      "description": "Municipal tax escrow adjustment",
      "escrow_component": 420,
      "interest_component": 0,
      "principal_component": 0,
      "reference": "MRTREF4102041009",
      "remaining_principal": 1630280,
      "status": "BOOKED",
      "transaction_id": "MRT-410204-1009",
      "transaction_sequence": 1009,
      "transaction_type": "escrow_adjustment",
      "value_date": "2026-05-16"
    }
  },
  "savings_accounts": {
    "410201": {
      "account_id": 410201,
      "accrued_interest_ytd": 1468.22,
      "auto_transfer_source_account_id": 410201,
      "available_balance": 91840.55,
      "compounding_frequency": "Monthly",
      "current_balance": 91840.55,
      "goal_name": "Emergency Fund",
      "interest_rate": 3.15,
      "maturity_date": "Open-ended",
      "monthly_contribution": 1800,
      "product_id": "SAV-410201"
    },
    "410208": {
      "account_id": 410208,
      "accrued_interest_ytd": 2084.41,
      "auto_transfer_source_account_id": 410205,
      "available_balance": 124560.1,
      "compounding_frequency": "Monthly",
      "current_balance": 124560.1,
      "goal_name": "Property Tax Reserve",
      "interest_rate": 3.35,
      "maturity_date": "Open-ended",
      "monthly_contribution": 2500,
      "product_id": "SAV-410208"
    },
    "410210": {
      "account_id": 410210,
      "accrued_interest_ytd": 1294.37,
      "auto_transfer_source_account_id": 410210,
      "available_balance": 75640.2,
      "compounding_frequency": "Monthly",
      "current_balance": 75640.2,
      "goal_name": "Family Buffer",
      "interest_rate": 3.25,
      "maturity_date": "Open-ended",
      "monthly_contribution": 1500,
      "product_id": "SAV-410210"
    }
  },
  "savings_transactions": {
    "410201-1": {
      "account_id": 410201,
      "amount": 2500,
      "balance_after": 90500,
      "booked_at": "2026-05-24T07:00:00Z",
      "channel": "INTERNAL_TRANSFER",
      "counterparty_name": "Checking account",
      "currency": "ILS",
      "description": "Monthly savings contribution",
      "direction": "credit",
      "interest_amount": 0,
      "reference": "SAVREF4102011001",
      "related_account_id": 410201,
      "status": "BOOKED",
      "transaction_id": "SAV-410201-1001",
      "transaction_sequence": 1001,
      "transaction_type": "standing_order_in",
      "value_date": "2026-05-24"
    },
    "410201-10": {
      "account_id": 410201,
      "amount": 82.1,
      "balance_after": 90674.15,
      "booked_at": "2026-05-15T08:45:00Z",
      "channel": "SYSTEM",
      "counterparty_name": "Bank interest",
      "currency": "ILS",
      "description": "Bonus interest credit",
      "direction": "credit",
      "interest_amount": 75.35,
      "reference": "SAVREF4102011010",
      "related_account_id": 410201,
      "status": "BOOKED",
      "transaction_id": "SAV-410201-1010",
      "transaction_sequence": 1010,
      "transaction_type": "bonus_interest",
      "value_date": "2026-05-15"
    },
    "410201-11": {
      "account_id": 410201,
      "amount": 2600,
      "balance_after": 91602.5,
      "booked_at": "2026-05-14T09:50:00Z",
      "channel": "INTERNAL_TRANSFER",
      "counterparty_name": "Checking account",
      "currency": "ILS",
      "description": "Monthly savings contribution",
      "direction": "credit",
      "interest_amount": 1.5,
      "reference": "SAVREF4102011011",
      "related_account_id": 410201,
      "status": "BOOKED",
      "transaction_id": "SAV-410201-1011",
      "transaction_sequence": 1011,
      "transaction_type": "standing_order_in",
      "value_date": "2026-05-14"
    },
    "410201-12": {
      "account_id": 410201,
      "amount": 131.15,
      "balance_after": 90812.4,
      "booked_at": "2026-05-13T10:55:00Z",
      "channel": "SYSTEM",
      "counterparty_name": "Bank interest",
      "currency": "ILS",
      "description": "Interest accrual",
      "direction": "credit",
      "interest_amount": 120.15,
      "reference": "SAVREF4102011012",
      "related_account_id": 410201,
      "status": "BOOKED",
      "transaction_id": "SAV-410201-1012",
      "transaction_sequence": 1012,
      "transaction_type": "interest_credit",
      "value_date": "2026-05-13"
    },
    "410201-13": {
      "account_id": 410201,
      "amount": 1004,
      "balance_after": 90938,
      "booked_at": "2026-05-12T11:00:00Z",
      "channel": "BRANCH",
      "counterparty_name": "Branch teller",
      "currency": "ILS",
      "description": "Cash deposit at branch",
      "direction": "credit",
      "interest_amount": 1.8,
      "reference": "SAVREF4102011013",
      "related_account_id": 410201,
      "status": "BOOKED",
      "transaction_id": "SAV-410201-1013",
      "transaction_sequence": 1013,
      "transaction_type": "branch_cash_deposit",
      "value_date": "2026-05-12"
    },
    "410201-14": {
      "account_id": 410201,
      "amount": 738.5,
      "balance_after": 90185.4,
      "booked_at": "2026-05-11T12:05:00Z",
      "channel": "INTERNAL_TRANSFER",
      "counterparty_name": "Checking account",
      "currency": "ILS",
      "description": "Transfer to checking",
      "direction": "debit",
      "interest_amount": 1.95,
      "reference": "SAVREF4102011014",
      "related_account_id": 410201,
      "status": "BOOKED",
      "transaction_id": "SAV-410201-1014",
      "transaction_sequence": 1014,
      "transaction_type": "standing_order_out",
      "value_date": "2026-05-11"
    },
    "410201-15": {
      "account_id": 410201,
      "amount": 86.6,
      "balance_after": 90770.9,
      "booked_at": "2026-05-10T13:10:00Z",
      "channel": "SYSTEM",
      "counterparty_name": "Bank interest",
      "currency": "ILS",
      "description": "Bonus interest credit",
      "direction": "credit",
      "interest_amount": 76.1,
      "reference": "SAVREF4102011015",
      "related_account_id": 410201,
      "status": "BOOKED",
      "transaction_id": "SAV-410201-1015",
      "transaction_sequence": 1015,
      "transaction_type": "bonus_interest",
      "value_date": "2026-05-10"
    },
    "410201-16": {
      "account_id": 410201,
      "amount": 2650,
      "balance_after": 92153.75,
      "booked_at": "2026-05-09T14:15:00Z",
      "channel": "INTERNAL_TRANSFER",
      "counterparty_name": "Checking account",
      "currency": "ILS",
      "description": "Monthly savings contribution",
      "direction": "credit",
      "interest_amount": 2.25,
      "reference": "SAVREF4102011016",
      "related_account_id": 410201,
      "status": "BOOKED",
      "transaction_id": "SAV-410201-1016",
      "transaction_sequence": 1016,
      "transaction_type": "standing_order_in",
      "value_date": "2026-05-09"
    },
    "410201-17": {
      "account_id": 410201,
      "amount": 136.9,
      "balance_after": 90954.4,
      "booked_at": "2026-05-08T07:20:00Z",
      "channel": "SYSTEM",
      "counterparty_name": "Bank interest",
      "currency": "ILS",
      "description": "Interest accrual",
      "direction": "credit",
      "interest_amount": 120.9,
      "reference": "SAVREF4102011017",
      "related_account_id": 410201,
      "status": "BOOKED",
      "transaction_id": "SAV-410201-1017",
      "transaction_sequence": 1017,
      "transaction_type": "interest_credit",
      "value_date": "2026-05-08"
    },
    "410201-18": {
      "account_id": 410201,
      "amount": 1039,
      "balance_after": 91120.5,
      "booked_at": "2026-05-07T08:25:00Z",
      "channel": "BRANCH",
      "counterparty_name": "Branch teller",
      "currency": "ILS",
      "description": "Cash deposit at branch",
      "direction": "credit",
      "interest_amount": 2.55,
      "reference": "SAVREF4102011018",
      "related_account_id": 410201,
      "status": "BOOKED",
      "transaction_id": "SAV-410201-1018",
      "transaction_sequence": 1018,
      "transaction_type": "branch_cash_deposit",
      "value_date": "2026-05-07"
    },
    "410201-19": {
      "account_id": 410201,
      "amount": 761,
      "balance_after": 90064.4,
      "booked_at": "2026-05-06T09:30:00Z",
      "channel": "INTERNAL_TRANSFER",
      "counterparty_name": "Checking account",
      "currency": "ILS",
      "description": "Transfer to checking",
      "direction": "debit",
      "interest_amount": 2.7,
      "reference": "SAVREF4102011019",
      "related_account_id": 410201,
      "status": "BOOKED",
      "transaction_id": "SAV-410201-1019",
      "transaction_sequence": 1019,
      "transaction_type": "standing_order_out",
      "value_date": "2026-05-06"
    },
    "410201-2": {
      "account_id": 410201,
      "amount": 119.65,
      "balance_after": 90528.4,
      "booked_at": "2026-05-23T08:05:00Z",
      "channel": "SYSTEM",
      "counterparty_name": "Bank interest",
      "currency": "ILS",
      "description": "Interest accrual",
      "direction": "credit",
      "interest_amount": 118.65,
      "reference": "SAVREF4102011002",
      "related_account_id": 410201,
      "status": "BOOKED",
      "transaction_id": "SAV-410201-1002",
      "transaction_sequence": 1002,
      "transaction_type": "interest_credit",
      "value_date": "2026-05-23"
    },
    "410201-20": {
      "account_id": 410201,
      "amount": 91.1,
      "balance_after": 90867.65,
      "booked_at": "2026-05-05T10:35:00Z",
      "channel": "SYSTEM",
      "counterparty_name": "Bank interest",
      "currency": "ILS",
      "description": "Bonus interest credit",
      "direction": "credit",
      "interest_amount": 76.85,
      "reference": "SAVREF4102011020",
      "related_account_id": 410201,
      "status": "BOOKED",
      "transaction_id": "SAV-410201-1020",
      "transaction_sequence": 1020,
      "transaction_type": "bonus_interest",
      "value_date": "2026-05-05"
    },
    "410201-3": {
      "account_id": 410201,
      "amount": 934,
      "balance_after": 90573,
      "booked_at": "2026-05-22T09:10:00Z",
      "channel": "BRANCH",
      "counterparty_name": "Branch teller",
      "currency": "ILS",
      "description": "Cash deposit at branch",
      "direction": "credit",
      "interest_amount": 0.3,
      "reference": "SAVREF4102011003",
      "related_account_id": 410201,
      "status": "BOOKED",
      "transaction_id": "SAV-410201-1003",
      "transaction_sequence": 1003,
      "transaction_type": "branch_cash_deposit",
      "value_date": "2026-05-22"
    },
    "410201-4": {
      "account_id": 410201,
      "amount": 693.5,
      "balance_after": 90427.4,
      "booked_at": "2026-05-21T10:15:00Z",
      "channel": "INTERNAL_TRANSFER",
      "counterparty_name": "Checking account",
      "currency": "ILS",
      "description": "Transfer to checking",
      "direction": "debit",
      "interest_amount": 0.45,
      "reference": "SAVREF4102011004",
      "related_account_id": 410201,
      "status": "BOOKED",
      "transaction_id": "SAV-410201-1004",
      "transaction_sequence": 1004,
      "transaction_type": "standing_order_out",
      "value_date": "2026-05-21"
    },
    "410201-5": {
      "account_id": 410201,
      "amount": 77.6,
      "balance_after": 90577.4,
      "booked_at": "2026-05-20T11:20:00Z",
      "channel": "SYSTEM",
      "counterparty_name": "Bank interest",
      "currency": "ILS",
      "description": "Bonus interest credit",
      "direction": "credit",
      "interest_amount": 74.6,
      "reference": "SAVREF4102011005",
      "related_account_id": 410201,
      "status": "BOOKED",
      "transaction_id": "SAV-410201-1005",
      "transaction_sequence": 1005,
      "transaction_type": "bonus_interest",
      "value_date": "2026-05-20"
    },
    "410201-6": {
      "account_id": 410201,
      "amount": 2550,
      "balance_after": 91051.25,
      "booked_at": "2026-05-19T12:25:00Z",
      "channel": "INTERNAL_TRANSFER",
      "counterparty_name": "Checking account",
      "currency": "ILS",
      "description": "Monthly savings contribution",
      "direction": "credit",
      "interest_amount": 0.75,
      "reference": "SAVREF4102011006",
      "related_account_id": 410201,
      "status": "BOOKED",
      "transaction_id": "SAV-410201-1006",
      "transaction_sequence": 1006,
      "transaction_type": "standing_order_in",
      "value_date": "2026-05-19"
    },
    "410201-7": {
      "account_id": 410201,
      "amount": 125.4,
      "balance_after": 90670.4,
      "booked_at": "2026-05-18T13:30:00Z",
      "channel": "SYSTEM",
      "counterparty_name": "Bank interest",
      "currency": "ILS",
      "description": "Interest accrual",
      "direction": "credit",
      "interest_amount": 119.4,
      "reference": "SAVREF4102011007",
      "related_account_id": 410201,
      "status": "BOOKED",
      "transaction_id": "SAV-410201-1007",
      "transaction_sequence": 1007,
      "transaction_type": "interest_credit",
      "value_date": "2026-05-18"
    },
    "410201-8": {
      "account_id": 410201,
      "amount": 969,
      "balance_after": 90755.5,
      "booked_at": "2026-05-17T14:35:00Z",
      "channel": "BRANCH",
      "counterparty_name": "Branch teller",
      "currency": "ILS",
      "description": "Cash deposit at branch",
      "direction": "credit",
      "interest_amount": 1.05,
      "reference": "SAVREF4102011008",
      "related_account_id": 410201,
      "status": "BOOKED",
      "transaction_id": "SAV-410201-1008",
      "transaction_sequence": 1008,
      "transaction_type": "branch_cash_deposit",
      "value_date": "2026-05-17"
    },
    "410201-9": {
      "account_id": 410201,
      "amount": 716,
      "balance_after": 90306.4,
      "booked_at": "2026-05-16T07:40:00Z",
      "channel": "INTERNAL_TRANSFER",
      "counterparty_name": "Checking account",
      "currency": "ILS",
      "description": "Transfer to checking",
      "direction": "debit",
      "interest_amount": 1.2,
      "reference": "SAVREF4102011009",
      "related_account_id": 410201,
      "status": "BOOKED",
      "transaction_id": "SAV-410201-1009",
      "transaction_sequence": 1009,
      "transaction_type": "standing_order_out",
      "value_date": "2026-05-16"
    },
    "410208-1": {
      "account_id": 410208,
      "amount": 2620,
      "balance_after": 123200,
      "booked_at": "2026-05-24T07:00:00Z",
      "channel": "INTERNAL_TRANSFER",
      "counterparty_name": "Checking account",
      "currency": "ILS",
      "description": "Monthly savings contribution",
      "direction": "credit",
      "interest_amount": 0,
      "reference": "SAVREF4102081001",
      "related_account_id": 410205,
      "status": "BOOKED",
      "transaction_id": "SAV-410208-1001",
      "transaction_sequence": 1001,
      "transaction_type": "standing_order_in",
      "value_date": "2026-05-24"
    },
    "410208-10": {
      "account_id": 410208,
      "amount": 202.1,
      "balance_after": 123374.15,
      "booked_at": "2026-05-15T08:45:00Z",
      "channel": "SYSTEM",
      "counterparty_name": "Bank interest",
      "currency": "ILS",
      "description": "Bonus interest credit",
      "direction": "credit",
      "interest_amount": 75.35,
      "reference": "SAVREF4102081010",
      "related_account_id": 410205,
      "status": "BOOKED",
      "transaction_id": "SAV-410208-1010",
      "transaction_sequence": 1010,
      "transaction_type": "bonus_interest",
      "value_date": "2026-05-15"
    },
    "410208-11": {
      "account_id": 410208,
      "amount": 2720,
      "balance_after": 124302.5,
      "booked_at": "2026-05-14T09:50:00Z",
      "channel": "INTERNAL_TRANSFER",
      "counterparty_name": "Checking account",
      "currency": "ILS",
      "description": "Monthly savings contribution",
      "direction": "credit",
      "interest_amount": 1.5,
      "reference": "SAVREF4102081011",
      "related_account_id": 410205,
      "status": "BOOKED",
      "transaction_id": "SAV-410208-1011",
      "transaction_sequence": 1011,
      "transaction_type": "standing_order_in",
      "value_date": "2026-05-14"
    },
    "410208-12": {
      "account_id": 410208,
      "amount": 251.15,
      "balance_after": 123512.4,
      "booked_at": "2026-05-13T10:55:00Z",
      "channel": "SYSTEM",
      "counterparty_name": "Bank interest",
      "currency": "ILS",
      "description": "Interest accrual",
      "direction": "credit",
      "interest_amount": 120.15,
      "reference": "SAVREF4102081012",
      "related_account_id": 410205,
      "status": "BOOKED",
      "transaction_id": "SAV-410208-1012",
      "transaction_sequence": 1012,
      "transaction_type": "interest_credit",
      "value_date": "2026-05-13"
    },
    "410208-13": {
      "account_id": 410208,
      "amount": 1124,
      "balance_after": 123638,
      "booked_at": "2026-05-12T11:00:00Z",
      "channel": "BRANCH",
      "counterparty_name": "Branch teller",
      "currency": "ILS",
      "description": "Cash deposit at branch",
      "direction": "credit",
      "interest_amount": 1.8,
      "reference": "SAVREF4102081013",
      "related_account_id": 410205,
      "status": "BOOKED",
      "transaction_id": "SAV-410208-1013",
      "transaction_sequence": 1013,
      "transaction_type": "branch_cash_deposit",
      "value_date": "2026-05-12"
    },
    "410208-14": {
      "account_id": 410208,
      "amount": 858.5,
      "balance_after": 122885.4,
      "booked_at": "2026-05-11T12:05:00Z",
      "channel": "INTERNAL_TRANSFER",
      "counterparty_name": "Checking account",
      "currency": "ILS",
      "description": "Transfer to checking",
      "direction": "debit",
      "interest_amount": 1.95,
      "reference": "SAVREF4102081014",
      "related_account_id": 410205,
      "status": "BOOKED",
      "transaction_id": "SAV-410208-1014",
      "transaction_sequence": 1014,
      "transaction_type": "standing_order_out",
      "value_date": "2026-05-11"
    },
    "410208-15": {
      "account_id": 410208,
      "amount": 206.6,
      "balance_after": 123470.9,
      "booked_at": "2026-05-10T13:10:00Z",
      "channel": "SYSTEM",
      "counterparty_name": "Bank interest",
      "currency": "ILS",
      "description": "Bonus interest credit",
      "direction": "credit",
      "interest_amount": 76.1,
      "reference": "SAVREF4102081015",
      "related_account_id": 410205,
      "status": "BOOKED",
      "transaction_id": "SAV-410208-1015",
      "transaction_sequence": 1015,
      "transaction_type": "bonus_interest",
      "value_date": "2026-05-10"
    },
    "410208-16": {
      "account_id": 410208,
      "amount": 2770,
      "balance_after": 124853.75,
      "booked_at": "2026-05-09T14:15:00Z",
      "channel": "INTERNAL_TRANSFER",
      "counterparty_name": "Checking account",
      "currency": "ILS",
      "description": "Monthly savings contribution",
      "direction": "credit",
      "interest_amount": 2.25,
      "reference": "SAVREF4102081016",
      "related_account_id": 410205,
      "status": "BOOKED",
      "transaction_id": "SAV-410208-1016",
      "transaction_sequence": 1016,
      "transaction_type": "standing_order_in",
      "value_date": "2026-05-09"
    },
    "410208-17": {
      "account_id": 410208,
      "amount": 256.9,
      "balance_after": 123654.4,
      "booked_at": "2026-05-08T07:20:00Z",
      "channel": "SYSTEM",
      "counterparty_name": "Bank interest",
      "currency": "ILS",
      "description": "Interest accrual",
      "direction": "credit",
      "interest_amount": 120.9,
      "reference": "SAVREF4102081017",
      "related_account_id": 410205,
      "status": "BOOKED",
      "transaction_id": "SAV-410208-1017",
      "transaction_sequence": 1017,
      "transaction_type": "interest_credit",
      "value_date": "2026-05-08"
    },
    "410208-18": {
      "account_id": 410208,
      "amount": 1159,
      "balance_after": 123820.5,
      "booked_at": "2026-05-07T08:25:00Z",
      "channel": "BRANCH",
      "counterparty_name": "Branch teller",
      "currency": "ILS",
      "description": "Cash deposit at branch",
      "direction": "credit",
      "interest_amount": 2.55,
      "reference": "SAVREF4102081018",
      "related_account_id": 410205,
      "status": "BOOKED",
      "transaction_id": "SAV-410208-1018",
      "transaction_sequence": 1018,
      "transaction_type": "branch_cash_deposit",
      "value_date": "2026-05-07"
    },
    "410208-19": {
      "account_id": 410208,
      "amount": 881,
      "balance_after": 122764.4,
      "booked_at": "2026-05-06T09:30:00Z",
      "channel": "INTERNAL_TRANSFER",
      "counterparty_name": "Checking account",
      "currency": "ILS",
      "description": "Transfer to checking",
      "direction": "debit",
      "interest_amount": 2.7,
      "reference": "SAVREF4102081019",
      "related_account_id": 410205,
      "status": "BOOKED",
      "transaction_id": "SAV-410208-1019",
      "transaction_sequence": 1019,
      "transaction_type": "standing_order_out",
      "value_date": "2026-05-06"
    },
    "410208-2": {
      "account_id": 410208,
      "amount": 239.65,
      "balance_after": 123228.4,
      "booked_at": "2026-05-23T08:05:00Z",
      "channel": "SYSTEM",
      "counterparty_name": "Bank interest",
      "currency": "ILS",
      "description": "Interest accrual",
      "direction": "credit",
      "interest_amount": 118.65,
      "reference": "SAVREF4102081002",
      "related_account_id": 410205,
      "status": "BOOKED",
      "transaction_id": "SAV-410208-1002",
      "transaction_sequence": 1002,
      "transaction_type": "interest_credit",
      "value_date": "2026-05-23"
    },
    "410208-20": {
      "account_id": 410208,
      "amount": 211.1,
      "balance_after": 123567.65,
      "booked_at": "2026-05-05T10:35:00Z",
      "channel": "SYSTEM",
      "counterparty_name": "Bank interest",
      "currency": "ILS",
      "description": "Bonus interest credit",
      "direction": "credit",
      "interest_amount": 76.85,
      "reference": "SAVREF4102081020",
      "related_account_id": 410205,
      "status": "BOOKED",
      "transaction_id": "SAV-410208-1020",
      "transaction_sequence": 1020,
      "transaction_type": "bonus_interest",
      "value_date": "2026-05-05"
    },
    "410208-3": {
      "account_id": 410208,
      "amount": 1054,
      "balance_after": 123273,
      "booked_at": "2026-05-22T09:10:00Z",
      "channel": "BRANCH",
      "counterparty_name": "Branch teller",
      "currency": "ILS",
      "description": "Cash deposit at branch",
      "direction": "credit",
      "interest_amount": 0.3,
      "reference": "SAVREF4102081003",
      "related_account_id": 410205,
      "status": "BOOKED",
      "transaction_id": "SAV-410208-1003",
      "transaction_sequence": 1003,
      "transaction_type": "branch_cash_deposit",
      "value_date": "2026-05-22"
    },
    "410208-4": {
      "account_id": 410208,
      "amount": 813.5,
      "balance_after": 123127.4,
      "booked_at": "2026-05-21T10:15:00Z",
      "channel": "INTERNAL_TRANSFER",
      "counterparty_name": "Checking account",
      "currency": "ILS",
      "description": "Transfer to checking",
      "direction": "debit",
      "interest_amount": 0.45,
      "reference": "SAVREF4102081004",
      "related_account_id": 410205,
      "status": "BOOKED",
      "transaction_id": "SAV-410208-1004",
      "transaction_sequence": 1004,
      "transaction_type": "standing_order_out",
      "value_date": "2026-05-21"
    },
    "410208-5": {
      "account_id": 410208,
      "amount": 197.6,
      "balance_after": 123277.4,
      "booked_at": "2026-05-20T11:20:00Z",
      "channel": "SYSTEM",
      "counterparty_name": "Bank interest",
      "currency": "ILS",
      "description": "Bonus interest credit",
      "direction": "credit",
      "interest_amount": 74.6,
      "reference": "SAVREF4102081005",
      "related_account_id": 410205,
      "status": "BOOKED",
      "transaction_id": "SAV-410208-1005",
      "transaction_sequence": 1005,
      "transaction_type": "bonus_interest",
      "value_date": "2026-05-20"
    },
    "410208-6": {
      "account_id": 410208,
      "amount": 2670,
      "balance_after": 123751.25,
      "booked_at": "2026-05-19T12:25:00Z",
      "channel": "INTERNAL_TRANSFER",
      "counterparty_name": "Checking account",
      "currency": "ILS",
      "description": "Monthly savings contribution",
      "direction": "credit",
      "interest_amount": 0.75,
      "reference": "SAVREF4102081006",
      "related_account_id": 410205,
      "status": "BOOKED",
      "transaction_id": "SAV-410208-1006",
      "transaction_sequence": 1006,
      "transaction_type": "standing_order_in",
      "value_date": "2026-05-19"
    },
    "410208-7": {
      "account_id": 410208,
      "amount": 245.4,
      "balance_after": 123370.4,
      "booked_at": "2026-05-18T13:30:00Z",
      "channel": "SYSTEM",
      "counterparty_name": "Bank interest",
      "currency": "ILS",
      "description": "Interest accrual",
      "direction": "credit",
      "interest_amount": 119.4,
      "reference": "SAVREF4102081007",
      "related_account_id": 410205,
      "status": "BOOKED",
      "transaction_id": "SAV-410208-1007",
      "transaction_sequence": 1007,
      "transaction_type": "interest_credit",
      "value_date": "2026-05-18"
    },
    "410208-8": {
      "account_id": 410208,
      "amount": 1089,
      "balance_after": 123455.5,
      "booked_at": "2026-05-17T14:35:00Z",
      "channel": "BRANCH",
      "counterparty_name": "Branch teller",
      "currency": "ILS",
      "description": "Cash deposit at branch",
      "direction": "credit",
      "interest_amount": 1.05,
      "reference": "SAVREF4102081008",
      "related_account_id": 410205,
      "status": "BOOKED",
      "transaction_id": "SAV-410208-1008",
      "transaction_sequence": 1008,
      "transaction_type": "branch_cash_deposit",
      "value_date": "2026-05-17"
    },
    "410208-9": {
      "account_id": 410208,
      "amount": 836,
      "balance_after": 123006.4,
      "booked_at": "2026-05-16T07:40:00Z",
      "channel": "INTERNAL_TRANSFER",
      "counterparty_name": "Checking account",
      "currency": "ILS",
      "description": "Transfer to checking",
      "direction": "debit",
      "interest_amount": 1.2,
      "reference": "SAVREF4102081009",
      "related_account_id": 410205,
      "status": "BOOKED",
      "transaction_id": "SAV-410208-1009",
      "transaction_sequence": 1009,
      "transaction_type": "standing_order_out",
      "value_date": "2026-05-16"
    },
    "410210-1": {
      "account_id": 410210,
      "amount": 2580,
      "balance_after": 74880,
      "booked_at": "2026-05-24T07:00:00Z",
      "channel": "INTERNAL_TRANSFER",
      "counterparty_name": "Checking account",
      "currency": "ILS",
      "description": "Monthly savings contribution",
      "direction": "credit",
      "interest_amount": 0,
      "reference": "SAVREF4102101001",
      "related_account_id": 410210,
      "status": "BOOKED",
      "transaction_id": "SAV-410210-1001",
      "transaction_sequence": 1001,
      "transaction_type": "standing_order_in",
      "value_date": "2026-05-24"
    },
    "410210-10": {
      "account_id": 410210,
      "amount": 162.1,
      "balance_after": 75054.15,
      "booked_at": "2026-05-15T08:45:00Z",
      "channel": "SYSTEM",
      "counterparty_name": "Bank interest",
      "currency": "ILS",
      "description": "Bonus interest credit",
      "direction": "credit",
      "interest_amount": 75.35,
      "reference": "SAVREF4102101010",
      "related_account_id": 410210,
      "status": "BOOKED",
      "transaction_id": "SAV-410210-1010",
      "transaction_sequence": 1010,
      "transaction_type": "bonus_interest",
      "value_date": "2026-05-15"
    },
    "410210-11": {
      "account_id": 410210,
      "amount": 2680,
      "balance_after": 75982.5,
      "booked_at": "2026-05-14T09:50:00Z",
      "channel": "INTERNAL_TRANSFER",
      "counterparty_name": "Checking account",
      "currency": "ILS",
      "description": "Monthly savings contribution",
      "direction": "credit",
      "interest_amount": 1.5,
      "reference": "SAVREF4102101011",
      "related_account_id": 410210,
      "status": "BOOKED",
      "transaction_id": "SAV-410210-1011",
      "transaction_sequence": 1011,
      "transaction_type": "standing_order_in",
      "value_date": "2026-05-14"
    },
    "410210-12": {
      "account_id": 410210,
      "amount": 211.15,
      "balance_after": 75192.4,
      "booked_at": "2026-05-13T10:55:00Z",
      "channel": "SYSTEM",
      "counterparty_name": "Bank interest",
      "currency": "ILS",
      "description": "Interest accrual",
      "direction": "credit",
      "interest_amount": 120.15,
      "reference": "SAVREF4102101012",
      "related_account_id": 410210,
      "status": "BOOKED",
      "transaction_id": "SAV-410210-1012",
      "transaction_sequence": 1012,
      "transaction_type": "interest_credit",
      "value_date": "2026-05-13"
    },
    "410210-13": {
      "account_id": 410210,
      "amount": 1084,
      "balance_after": 75318,
      "booked_at": "2026-05-12T11:00:00Z",
      "channel": "BRANCH",
      "counterparty_name": "Branch teller",
      "currency": "ILS",
      "description": "Cash deposit at branch",
      "direction": "credit",
      "interest_amount": 1.8,
      "reference": "SAVREF4102101013",
      "related_account_id": 410210,
      "status": "BOOKED",
      "transaction_id": "SAV-410210-1013",
      "transaction_sequence": 1013,
      "transaction_type": "branch_cash_deposit",
      "value_date": "2026-05-12"
    },
    "410210-14": {
      "account_id": 410210,
      "amount": 818.5,
      "balance_after": 74565.4,
      "booked_at": "2026-05-11T12:05:00Z",
      "channel": "INTERNAL_TRANSFER",
      "counterparty_name": "Checking account",
      "currency": "ILS",
      "description": "Transfer to checking",
      "direction": "debit",
      "interest_amount": 1.95,
      "reference": "SAVREF4102101014",
      "related_account_id": 410210,
      "status": "BOOKED",
      "transaction_id": "SAV-410210-1014",
      "transaction_sequence": 1014,
      "transaction_type": "standing_order_out",
      "value_date": "2026-05-11"
    },
    "410210-15": {
      "account_id": 410210,
      "amount": 166.6,
      "balance_after": 75150.9,
      "booked_at": "2026-05-10T13:10:00Z",
      "channel": "SYSTEM",
      "counterparty_name": "Bank interest",
      "currency": "ILS",
      "description": "Bonus interest credit",
      "direction": "credit",
      "interest_amount": 76.1,
      "reference": "SAVREF4102101015",
      "related_account_id": 410210,
      "status": "BOOKED",
      "transaction_id": "SAV-410210-1015",
      "transaction_sequence": 1015,
      "transaction_type": "bonus_interest",
      "value_date": "2026-05-10"
    },
    "410210-16": {
      "account_id": 410210,
      "amount": 2730,
      "balance_after": 76533.75,
      "booked_at": "2026-05-09T14:15:00Z",
      "channel": "INTERNAL_TRANSFER",
      "counterparty_name": "Checking account",
      "currency": "ILS",
      "description": "Monthly savings contribution",
      "direction": "credit",
      "interest_amount": 2.25,
      "reference": "SAVREF4102101016",
      "related_account_id": 410210,
      "status": "BOOKED",
      "transaction_id": "SAV-410210-1016",
      "transaction_sequence": 1016,
      "transaction_type": "standing_order_in",
      "value_date": "2026-05-09"
    },
    "410210-17": {
      "account_id": 410210,
      "amount": 216.9,
      "balance_after": 75334.4,
      "booked_at": "2026-05-08T07:20:00Z",
      "channel": "SYSTEM",
      "counterparty_name": "Bank interest",
      "currency": "ILS",
      "description": "Interest accrual",
      "direction": "credit",
      "interest_amount": 120.9,
      "reference": "SAVREF4102101017",
      "related_account_id": 410210,
      "status": "BOOKED",
      "transaction_id": "SAV-410210-1017",
      "transaction_sequence": 1017,
      "transaction_type": "interest_credit",
      "value_date": "2026-05-08"
    },
    "410210-18": {
      "account_id": 410210,
      "amount": 1119,
      "balance_after": 75500.5,
      "booked_at": "2026-05-07T08:25:00Z",
      "channel": "BRANCH",
      "counterparty_name": "Branch teller",
      "currency": "ILS",
      "description": "Cash deposit at branch",
      "direction": "credit",
      "interest_amount": 2.55,
      "reference": "SAVREF4102101018",
      "related_account_id": 410210,
      "status": "BOOKED",
      "transaction_id": "SAV-410210-1018",
      "transaction_sequence": 1018,
      "transaction_type": "branch_cash_deposit",
      "value_date": "2026-05-07"
    },
    "410210-19": {
      "account_id": 410210,
      "amount": 841,
      "balance_after": 74444.4,
      "booked_at": "2026-05-06T09:30:00Z",
      "channel": "INTERNAL_TRANSFER",
      "counterparty_name": "Checking account",
      "currency": "ILS",
      "description": "Transfer to checking",
      "direction": "debit",
      "interest_amount": 2.7,
      "reference": "SAVREF4102101019",
      "related_account_id": 410210,
      "status": "BOOKED",
      "transaction_id": "SAV-410210-1019",
      "transaction_sequence": 1019,
      "transaction_type": "standing_order_out",
      "value_date": "2026-05-06"
    },
    "410210-2": {
      "account_id": 410210,
      "amount": 199.65,
      "balance_after": 74908.4,
      "booked_at": "2026-05-23T08:05:00Z",
      "channel": "SYSTEM",
      "counterparty_name": "Bank interest",
      "currency": "ILS",
      "description": "Interest accrual",
      "direction": "credit",
      "interest_amount": 118.65,
      "reference": "SAVREF4102101002",
      "related_account_id": 410210,
      "status": "BOOKED",
      "transaction_id": "SAV-410210-1002",
      "transaction_sequence": 1002,
      "transaction_type": "interest_credit",
      "value_date": "2026-05-23"
    },
    "410210-20": {
      "account_id": 410210,
      "amount": 171.1,
      "balance_after": 75247.65,
      "booked_at": "2026-05-05T10:35:00Z",
      "channel": "SYSTEM",
      "counterparty_name": "Bank interest",
      "currency": "ILS",
      "description": "Bonus interest credit",
      "direction": "credit",
      "interest_amount": 76.85,
      "reference": "SAVREF4102101020",
      "related_account_id": 410210,
      "status": "BOOKED",
      "transaction_id": "SAV-410210-1020",
      "transaction_sequence": 1020,
      "transaction_type": "bonus_interest",
      "value_date": "2026-05-05"
    },
    "410210-3": {
      "account_id": 410210,
      "amount": 1014,
      "balance_after": 74953,
      "booked_at": "2026-05-22T09:10:00Z",
      "channel": "BRANCH",
      "counterparty_name": "Branch teller",
      "currency": "ILS",
      "description": "Cash deposit at branch",
      "direction": "credit",
      "interest_amount": 0.3,
      "reference": "SAVREF4102101003",
      "related_account_id": 410210,
      "status": "BOOKED",
      "transaction_id": "SAV-410210-1003",
      "transaction_sequence": 1003,
      "transaction_type": "branch_cash_deposit",
      "value_date": "2026-05-22"
    },
    "410210-4": {
      "account_id": 410210,
      "amount": 773.5,
      "balance_after": 74807.4,
      "booked_at": "2026-05-21T10:15:00Z",
      "channel": "INTERNAL_TRANSFER",
      "counterparty_name": "Checking account",
      "currency": "ILS",
      "description": "Transfer to checking",
      "direction": "debit",
      "interest_amount": 0.45,
      "reference": "SAVREF4102101004",
      "related_account_id": 410210,
      "status": "BOOKED",
      "transaction_id": "SAV-410210-1004",
      "transaction_sequence": 1004,
      "transaction_type": "standing_order_out",
      "value_date": "2026-05-21"
    },
    "410210-5": {
      "account_id": 410210,
      "amount": 157.6,
      "balance_after": 74957.4,
      "booked_at": "2026-05-20T11:20:00Z",
      "channel": "SYSTEM",
      "counterparty_name": "Bank interest",
      "currency": "ILS",
      "description": "Bonus interest credit",
      "direction": "credit",
      "interest_amount": 74.6,
      "reference": "SAVREF4102101005",
      "related_account_id": 410210,
      "status": "BOOKED",
      "transaction_id": "SAV-410210-1005",
      "transaction_sequence": 1005,
      "transaction_type": "bonus_interest",
      "value_date": "2026-05-20"
    },
    "410210-6": {
      "account_id": 410210,
      "amount": 2630,
      "balance_after": 75431.25,
      "booked_at": "2026-05-19T12:25:00Z",
      "channel": "INTERNAL_TRANSFER",
      "counterparty_name": "Checking account",
      "currency": "ILS",
      "description": "Monthly savings contribution",
      "direction": "credit",
      "interest_amount": 0.75,
      "reference": "SAVREF4102101006",
      "related_account_id": 410210,
      "status": "BOOKED",
      "transaction_id": "SAV-410210-1006",
      "transaction_sequence": 1006,
      "transaction_type": "standing_order_in",
      "value_date": "2026-05-19"
    },
    "410210-7": {
      "account_id": 410210,
      "amount": 205.4,
      "balance_after": 75050.4,
      "booked_at": "2026-05-18T13:30:00Z",
      "channel": "SYSTEM",
      "counterparty_name": "Bank interest",
      "currency": "ILS",
      "description": "Interest accrual",
      "direction": "credit",
      "interest_amount": 119.4,
      "reference": "SAVREF4102101007",
      "related_account_id": 410210,
      "status": "BOOKED",
      "transaction_id": "SAV-410210-1007",
      "transaction_sequence": 1007,
      "transaction_type": "interest_credit",
      "value_date": "2026-05-18"
    },
    "410210-8": {
      "account_id": 410210,
      "amount": 1049,
      "balance_after": 75135.5,
      "booked_at": "2026-05-17T14:35:00Z",
      "channel": "BRANCH",
      "counterparty_name": "Branch teller",
      "currency": "ILS",
      "description": "Cash deposit at branch",
      "direction": "credit",
      "interest_amount": 1.05,
      "reference": "SAVREF4102101008",
      "related_account_id": 410210,
      "status": "BOOKED",
      "transaction_id": "SAV-410210-1008",
      "transaction_sequence": 1008,
      "transaction_type": "branch_cash_deposit",
      "value_date": "2026-05-17"
    },
    "410210-9": {
      "account_id": 410210,
      "amount": 796,
      "balance_after": 74686.4,
      "booked_at": "2026-05-16T07:40:00Z",
      "channel": "INTERNAL_TRANSFER",
      "counterparty_name": "Checking account",
      "currency": "ILS",
      "description": "Transfer to checking",
      "direction": "debit",
      "interest_amount": 1.2,
      "reference": "SAVREF4102101009",
      "related_account_id": 410210,
      "status": "BOOKED",
      "transaction_id": "SAV-410210-1009",
      "transaction_sequence": 1009,
      "transaction_type": "standing_order_out",
      "value_date": "2026-05-16"
    }
  },
  "seed_summary": {
    "account_count": 10,
    "customer_count": 6,
    "product_counts": {
      "checking": 4,
      "credit_card": 2,
      "foreign_currency": 1,
      "investments": 2,
      "mortgage": 1,
      "savings": 3
    },
    "relationship_count": 14,
    "scenario_coverage": [
      "Customer 200000008 has one personal account.",
      "Customer 200000016 has two personal accounts.",
      "Customers 200000024 and 200000032 share one mortgage account.",
      "Customers 200000032 and 200000040 share three joint accounts and each also has one personal account.",
      "Customer 036255388 has one personal account with checking and savings products."
    ],
    "supported_actions": [
      "Transfer funds between checking, savings, and foreign-currency wallets.",
      "Change customer phone numbers.",
      "Change credit-card limits."
    ],
    "transaction_counts": {
      "checking": 80,
      "credit_card": 40,
      "foreign_currency": 20,
      "investments": 40,
      "mortgage": 20,
      "savings": 60
    }
  }
};

  const PRODUCT_LABELS = {
    checking: "עובר ושב",
    savings: "חיסכון",
    mortgage: "משכנתא",
    investments: "השקעות",
    credit_card: "כרטיס אשראי",
    foreign_currency: "מט״ח"
  };

  const HEBREW_FIRST_NAMES = {
    Alice: "אליס",
    Ben: "בן",
    Carla: "קרלה",
    David: "דוד",
    Emma: "אמה",
    Yosi: "יוסי"
  };

  const HEBREW_FULL_NAMES = {
    "Alice Levi": "אליס לוי",
    "Ben Cohen": "בן כהן",
    "Carla Haddad": "קרלה חדאד",
    "David Mizrahi": "דוד מזרחי",
    "Emma Rabinovich": "אמה רבינוביץ׳",
    "Yosi Katzir": "יוסי קציר"
  };

  const ACCOUNT_NAME_HEBREW = {
    "Alice Main": "אליס ראשי",
    "Alice Everyday Banking": "הבנקאות היומיומית של אליס",
    Salary: "משכורת",
    "Ben Salary Checking": "חשבון המשכורת של בן",
    "Growth Portfolio": "תיק צמיחה",
    "Ben Growth Investments": "תיק ההשקעות של בן",
    "Home Loan": "הלוואת דיור",
    "Shared Mortgage": "משכנתא משותפת",
    "Carla and David Home Loan": "משכנתא קרלה ודוד",
    Household: "משק בית",
    "David and Emma Household Checking": "עובר ושב משותף דוד ואמה",
    "Joint Portfolio": "תיק השקעות משותף",
    "David and Emma Joint Investments": "השקעות משותפות דוד ואמה",
    "FX Wallet": "ארנק מט״ח",
    "David and Emma FX Wallet": "ארנק מט״ח משותף",
    "Reserve Savings": "חיסכון רזרבה",
    "David Reserve Savings": "חיסכון רזרבה של דוד",
    "Travel Rewards": "כרטיס נסיעות",
    "Emma Platinum Card": "כרטיס פלטינום של אמה",
    Main: "ראשי",
    "Yosi Personal Banking": "החשבון האישי של יוסי"
  };

  const VALUE_HEBREW = {
    Monthly: "חודשית",
    "Open-ended": "ללא מועד סיום",
    Fixed: "קבועה",
    Current: "תקין",
    Moderate: "בינונית",
    Balanced: "מאוזנת",
    Growth: "צמיחה",
    Conservative: "שמרנית",
    "Balanced Income": "הכנסה מאוזנת",
    "Emergency Fund": "קרן חירום",
    "Property Tax Reserve": "רזרבת מסי נכס",
    "Family Buffer": "כרית ביטחון משפחתית",
    Verified: "מאומת"
  };

  const DESCRIPTION_HEBREW = {
    "Salary deposit": "הפקדת משכורת",
    "Supermarket purchase": "קנייה בסופר",
    "Electric utility payment": "תשלום חשמל",
    "ATM cash withdrawal": "משיכת מזומן",
    "Incoming bank transfer": "העברה נכנסת",
    "Monthly savings contribution": "הפקדה חודשית לחיסכון",
    "Interest accrual": "ריבית שנצברה",
    "Cash deposit at branch": "הפקדת מזומן בסניף",
    "Transfer to checking": "העברה לעובר ושב",
    "Bonus interest credit": "ריבית בונוס",
    "Scheduled mortgage payment": "תשלום משכנתא מתוכנן",
    "Extra principal reduction": "תשלום נוסף לקרן",
    "Municipal tax escrow adjustment": "התאמת נאמנות מסים",
    "ETF purchase": "קניית ETF",
    "Dividend credit": "זיכוי דיבידנד",
    "Equity sale": "מכירת מניה",
    "Portfolio management fee": "דמי ניהול תיק",
    "Bond coupon credit": "זיכוי קופון אג״ח",
    "Retail purchase": "רכישה בכרטיס",
    "Restaurant charge": "חיוב במסעדה",
    "Fuel station charge": "תדלוק",
    "Card payment received": "תשלום לכרטיס התקבל",
    "Merchant refund": "זיכוי מבית עסק",
    "ILS to EUR conversion": "המרה משקל לאירו",
    "ILS to USD conversion": "המרה משקל לדולר",
    "Card purchase abroad": "רכישה בחו״ל",
    "Incoming foreign currency wire": "העברת מט״ח נכנסת",
    "Cash load to ILS wallet": "טעינת שקלים לארנק"
  };

  const COUNTERPARTY_HEBREW = {
    Employer: "מעסיק",
    Shufersal: "שופרסל",
    IEC: "חברת החשמל",
    "Bank ATM": "כספומט הבנק",
    "Internal transfer": "העברה פנימית",
    "Checking account": "חשבון עובר ושב",
    "Bank interest": "ריבית הבנק",
    "Branch teller": "פקיד סניף",
    "Bank payment": "תשלום בנקאי"
  };

  const MONTHS_HEBREW = {
    ינואר: "01",
    פברואר: "02",
    מרץ: "03",
    אפריל: "04",
    מאי: "05",
    יוני: "06",
    יולי: "07",
    אוגוסט: "08",
    ספטמבר: "09",
    אוקטובר: "10",
    נובמבר: "11",
    דצמבר: "12"
  };

  function deepClone(value) {
    return JSON.parse(JSON.stringify(value));
  }

  function asArray(value) {
    if (!value) return [];
    return Array.isArray(value) ? value : [value];
  }

  function getByPath(root, path) {
    try {
      return path.split(".").reduce((node, key) => {
        if (node === undefined || node === null) return undefined;
        if (key.endsWith("]")) {
          const match = key.match(/^(.+)\[(\d+)\]$/);
          if (!match) return undefined;
          return node[match[1]] ? node[match[1]][Number(match[2])] : undefined;
        }
        return node[key];
      }, root);
    } catch (error) {
      return undefined;
    }
  }

  function valueToText(value) {
    if (value === undefined || value === null) return "";
    if (typeof value === "string") return value;
    if (typeof value === "number" || typeof value === "boolean") return String(value);
    return "";
  }

  function normalizeHebrewText(text) {
    return valueToText(text)
      .replace(/[\u200e\u200f]/g, "")
      .replace(/[“”]/g, '"')
      .replace(/[‘’]/g, "'")
      .replace(/[؟]/g, "?")
      .replace(/[،]/g, ",")
      .replace(/\u05BE/g, "-")
      .replace(/\s+/g, " ")
      .trim();
  }

  function getUserUtterance(input) {
    const candidates = [
      "text",
      "data.text",
      "payload.text",
      "payload.speech.alternatives[0].transcript",
      "payload.speech.alternatives.transcript",
      "payload.transcript",
      "payload.speech.transcript",
      "data.payload.text",
      "data.payload.transcript",
      "data.payload.speech.alternatives[0].transcript",
      "data.payload.speech.alternatives.transcript",
      "data.speech.alternatives[0].transcript",
      "data.speech.alternatives.transcript",
      "speech.alternatives[0].transcript",
      "speech.alternatives.transcript",
      "transcript",
      "input.text",
      "message.text",
      "request.text"
    ];

    for (const path of candidates) {
      const value = getByPath(input || {}, path);
      const text = normalizeHebrewText(value);
      if (text) return text;
    }

    const stack = [input || {}];
    const seen = [];
    while (stack.length) {
      const node = stack.shift();
      if (!node || typeof node !== "object" || seen.indexOf(node) >= 0) continue;
      seen.push(node);
      for (const key of Object.keys(node)) {
        const value = node[key];
        if (/^(text|transcript|utterance|message)$/i.test(key)) {
          const text = normalizeHebrewText(value);
          if (text) return text;
        }
        if (value && typeof value === "object") stack.push(value);
      }
    }
    return "";
  }

  function detectChannel(input) {
    const haystack = [
      getByPath(input || {}, "channel"),
      getByPath(input || {}, "source"),
      getByPath(input || {}, "endpointType"),
      getByPath(input || {}, "data.channel"),
      getByPath(input || {}, "data.source"),
      getByPath(input || {}, "payload.channel"),
      getByPath(input || {}, "payload.source"),
      getByPath(input || {}, "payload.type")
    ].map(valueToText).join(" ").toLowerCase();

    if (getByPath(input || {}, "payload.speech") || getByPath(input || {}, "data.payload.speech") || getByPath(input || {}, "speech")) return "voice";
    if (/voice|phone|telephony|audio|speech|call|sip|ivr/.test(haystack)) return "voice";
    return "text";
  }

  function normalizeCustomerId(value) {
    const digits = valueToText(value).replace(/\D/g, "");
    if (!digits) return "";
    if (digits.length <= 9) return digits.padStart(9, "0");
    const nine = digits.match(/\d{9}/);
    return nine ? nine[0] : digits;
  }

  function stripLeadingZeros(value) {
    return normalizeCustomerId(value).replace(/^0+/, "") || "0";
  }

  function getData(context) {
    if (context && context.bankDemo && context.bankDemo.data) return context.bankDemo.data;
    return BANK_DEMO_DATA;
  }

  function initializeMockData(context) {
    if (!context.bankDemo || !context.bankDemo.initialized) {
      context.bankDemo = {
        initialized: true,
        channelType: "text",
        customerId: null,
        customer: null,
        authenticated: false,
        authAttempts: 0,
        pendingInitialUtterance: null,
        selectedAccountId: null,
        selectedProductType: null,
        pendingAction: null,
        lastTransactionResults: [],
        simulatedChanges: [],
        stage: "start",
        customerAccounts: [],
        pendingConfirmation: null,
        lastResponse: "",
        data: deepClone(BANK_DEMO_DATA)
      };
    }
    const state = context.bankDemo;
    if (!state.data) state.data = deepClone(BANK_DEMO_DATA);
    if (!state.simulatedChanges) state.simulatedChanges = [];
    if (!state.lastTransactionResults) state.lastTransactionResults = [];
    if (!state.customerAccounts) state.customerAccounts = [];
    return state;
  }

  function resetBankDemo(context) {
    context.bankDemo = null;
    return initializeMockData(context);
  }

  function findCustomer(customerId, data) {
    const id = normalizeCustomerId(customerId);
    const customers = (data || BANK_DEMO_DATA).customer_details || {};
    if (customers[id]) return customers[id];
    const stripped = stripLeadingZeros(id);
    for (const key of Object.keys(customers)) {
      if (stripLeadingZeros(key) === stripped) return customers[key];
    }
    return null;
  }

  function verifyPasskey(customerId, passkey, data) {
    const customer = findCustomer(customerId, data);
    if (!customer) return false;
    return valueToText(passkey).trim() === valueToText(customer.personal_passkey).trim();
  }

  function hebrewFirstName(customer) {
    return HEBREW_FIRST_NAMES[valueToText(customer && customer.first_name)] || valueToText(customer && customer.first_name) || "לקוח";
  }

  function hebrewFullName(customer) {
    return HEBREW_FULL_NAMES[valueToText(customer && customer.full_name)] || valueToText(customer && customer.full_name) || hebrewFirstName(customer);
  }

  function getCustomerAccounts(customerId, data) {
    const bankData = data || BANK_DEMO_DATA;
    const id = normalizeCustomerId(customerId);
    const stripped = stripLeadingZeros(id);
    const relationships = Object.values(bankData.associated_accounts || {}).filter((rel) => {
      const relId = stripLeadingZeros(rel.customer_id);
      return relId === stripped && valueToText(rel.relationship_status).toUpperCase() === "ACTIVE";
    });

    return relationships.map((rel) => {
      const account = (bankData.account_registry || {})[String(rel.account_id)] || {};
      return Object.assign({}, account, {
        accountId: String(rel.account_id),
        relationship: rel,
        account_nickname: rel.account_nickname || account.account_label || String(rel.account_id),
        product_types: account.product_types || []
      });
    }).filter((account) => valueToText(account.status).toLowerCase() === "active")
      .sort((a, b) => Number(a.account_id) - Number(b.account_id));
  }

  function getProductsForAccount(accountId, data) {
    const bankData = data || BANK_DEMO_DATA;
    const account = (bankData.account_registry || {})[String(accountId)] || {};
    const declared = account.product_types || [];
    return declared.filter((productType) => getProductRecord(accountId, productType, bankData));
  }

  function getProductRecord(accountId, productType, data) {
    const bankData = data || BANK_DEMO_DATA;
    const key = String(accountId);
    const mapByProduct = {
      checking: bankData.checking_accounts,
      savings: bankData.savings_accounts,
      mortgage: bankData.mortgage_accounts,
      investments: bankData.investment_accounts,
      credit_card: bankData.credit_cards,
      foreign_currency: bankData.foreign_currency_accounts
    };
    return (mapByProduct[productType] || {})[key] || null;
  }

  function productLabel(productType) {
    return PRODUCT_LABELS[productType] || productType || "מוצר";
  }

  function translateValue(value) {
    return VALUE_HEBREW[value] || value || "";
  }

  function hebrewAccountName(account) {
    return ACCOUNT_NAME_HEBREW[account.account_nickname] || ACCOUNT_NAME_HEBREW[account.account_label] || account.account_nickname || account.account_label || "חשבון";
  }

  function accountDisplayName(account) {
    const nickname = hebrewAccountName(account);
    const products = (account.product_types || []).map(productLabel).join(", ");
    const last4 = valueToText(account.account_number_masked).slice(-4);
    const ownership = account.ownership_model === "JOINT" ? "משותף" : "אישי";
    return `${nickname} - ${ownership}, ${products}, מסתיים ב-${last4}`;
  }

  function formatAccountSelection(accounts) {
    const lines = accounts.map((account, idx) => `${idx + 1}. ${accountDisplayName(account)}`);
    return `מצאתי כמה חשבונות. באיזה חשבון תרצה להשתמש?\n${lines.join("\n")}`;
  }

  function resolveAccountSelection(text, accounts) {
    const normalized = normalizeHebrewText(text).toLowerCase();
    const numberMatch = normalized.match(/(?:^|\D)(\d{1,2})(?:\D|$)/);
    if (numberMatch) {
      const index = Number(numberMatch[1]) - 1;
      if (accounts[index]) return accounts[index];
    }

    for (const account of accounts) {
      const last4 = valueToText(account.account_number_masked).slice(-4);
      const tokens = [account.account_nickname, account.account_label, account.accountId, account.account_id, last4]
        .map(valueToText)
        .filter(Boolean)
        .map((s) => s.toLowerCase());
      if (tokens.some((token) => token && normalized.indexOf(token) >= 0)) return account;
    }

    const productTypes = detectProductTypes(normalized);
    for (const productType of productTypes) {
      const matches = accounts.filter((account) => (account.product_types || []).indexOf(productType) >= 0);
      if (matches.length === 1) return matches[0];
    }
    return null;
  }

  function detectProductTypes(text) {
    const t = normalizeHebrewText(text).toLowerCase();
    const products = [];
    const add = (productType) => { if (products.indexOf(productType) < 0) products.push(productType); };

    if (/עו["׳״']?ש|עובר ושב|מהחשבון|מהחשבון שלי|חשבון עו|חשבון הבנק/.test(t)) add("checking");
    if (/חיסכון|חסכון|פיקדון|פקדון/.test(t)) add("savings");
    if (/משכנתא|הלוואת דיור|דיור/.test(t)) add("mortgage");
    if (/השקעות|תיק השקעות|ניירות ערך|ניירות|בורסה|aapl|msft|schd|eisl|vxus|bnd/.test(t)) add("investments");
    if (/כרטיס אשראי|כרטיס|אשראי|מסגרת|נקודות/.test(t)) add("credit_card");
    if (/מט["׳״']?ח|דולר|דולרים|אירו|יורו|ארנק|usd|eur|gbp|מטבע/.test(t)) add("foreign_currency");
    return products;
  }

  function detectProduct(text) {
    const products = detectProductTypes(text);
    return products.length === 1 ? products[0] : null;
  }

  function hasAny(text, terms) {
    const t = normalizeHebrewText(text).toLowerCase();
    return terms.some((term) => t.indexOf(term.toLowerCase()) >= 0);
  }

  function detectServiceAction(text) {
    const t = normalizeHebrewText(text).toLowerCase();
    if (/שנה טלפון|עדכן טלפון|לעדכן.*טלפון|החלף מספר|שינוי מספר|מספר הטלפון/.test(t)) return "update_phone";
    if (/הגדל מסגרת|להגדיל.*מסגרת|הקטן מסגרת|להקטין.*מסגרת|שנה מסגרת|לשנות.*מסגרת|מסגרת אשראי|מסגרת הכרטיס/.test(t)) return "change_credit_limit";
    if (/שנה הפקדה חודשית|הפקדה חודשית|עדכן.*חיסכון|הוראת קבע.*חיסכון/.test(t)) return "change_savings_contribution";
    if (/פרטים אישיים|פרופיל|הפרטים שלי|המידע שלי/.test(t)) return "show_profile";
    return null;
  }

  function detectIntent(text) {
    const t = normalizeHebrewText(text).toLowerCase();
    const serviceAction = detectServiceAction(t);
    if (serviceAction) return { category: "service", action: serviceAction, productType: detectProduct(t), productTypes: detectProductTypes(t) };

    if (/לפתוח חשבון חדש|פתיחת חשבון|פתח לי חשבון|חשבון חדש/.test(t)) return { category: "unsupported", action: "open_new_account" };

    const transactionTerms = ["תנועות", "עסקאות", "חיובים", "זיכויים", "קניות", "פירוט", "היסטוריה", "פעולה", "פעולות", "חיוב", "זיכוי"];
    const transferTerms = ["תעביר", "העברה", "להעביר", "לשלם", "תשלום", "הפקדה", "משיכה", "לקנות דולר", "לקנות אירו", "לקנות יורו", "המרה", "למשכנתא", "לכרטיס", "שלם"];
    const infoTerms = ["יתרה", "כמה כסף", "מסגרת", "אשראי פנוי", "נקודות", "תשלום הבא", "משכנתא", "תיק השקעות", "מט״ח", "מטח", "חיסכון", "עובר ושב", "שווי", "כמה נשאר", "מטבעות"];

    if (/תשלום (אחרון|האחרון)|חיוב (אחרון|האחרון)|פעולה (אחרונה|האחרונה)/.test(t)) {
      return { category: "transactions", action: "search_transactions", productType: detectProduct(t), productTypes: detectProductTypes(t) };
    }
    if (hasAny(t, transactionTerms)) return { category: "transactions", action: "search_transactions", productType: detectProduct(t), productTypes: detectProductTypes(t) };
    if (hasAny(t, transferTerms) && !/תשלום הבא/.test(t)) return { category: "money_movement", action: "transfer", productType: detectProduct(t), productTypes: detectProductTypes(t) };
    if (hasAny(t, infoTerms)) return { category: "info", action: "static_info", productType: detectProduct(t), productTypes: detectProductTypes(t) };
    if (/עזרה|מה אפשר|מה אתה יודע/.test(t)) return { category: "help", action: "help" };
    return { category: "unknown", action: "unknown", productType: detectProduct(t), productTypes: detectProductTypes(t) };
  }

  function containsActionRequest(text) {
    const intent = detectIntent(text);
    return ["transactions", "info", "money_movement", "service", "unsupported", "help"].indexOf(intent.category) >= 0;
  }

  function extractAmount(text) {
    const t = normalizeHebrewText(text).replace(/,/g, "");
    let match = t.match(/₪\s*([0-9]+(?:\.[0-9]+)?)/);
    if (!match) match = t.match(/([0-9]+(?:\.[0-9]+)?)\s*(₪|שקל|שקלים|ש״ח|שח|nis|ils|דולר|דולרים|usd|אירו|יורו|eur|פאונד|ליש"ט|gbp)?/i);
    if (!match) return null;
    const amount = Number(match[1]);
    if (!Number.isFinite(amount)) return null;
    const unit = valueToText(match[2]).toLowerCase();
    let currency = "ILS";
    if (/דולר|usd/.test(unit)) currency = "USD";
    if (/אירו|יורו|eur/.test(unit)) currency = "EUR";
    if (/פאונד|ליש|gbp/.test(unit)) currency = "GBP";
    return { amount, currency };
  }

  function addDays(dateString, days) {
    const date = new Date(`${dateString}T00:00:00Z`);
    date.setUTCDate(date.getUTCDate() + days);
    return date.toISOString().slice(0, 10);
  }

  function extractDateFilter(text) {
    const t = normalizeHebrewText(text).toLowerCase();
    let match = t.match(/(\d{1,2})[/.\-](\d{1,2})(?:[/.\-](\d{2,4}))?/);
    if (match) {
      const day = match[1].padStart(2, "0");
      const month = match[2].padStart(2, "0");
      const year = match[3] ? (match[3].length === 2 ? `20${match[3]}` : match[3]) : "2026";
      return { date: `${year}-${month}-${day}` };
    }

    match = t.match(/(\d{1,2})\s+ב?(ינואר|פברואר|מרץ|אפריל|מאי|יוני|יולי|אוגוסט|ספטמבר|אוקטובר|נובמבר|דצמבר)/);
    if (match) {
      return { date: `2026-${MONTHS_HEBREW[match[2]]}-${match[1].padStart(2, "0")}` };
    }

    if (/היום/.test(t)) return { date: DEMO_TODAY };
    if (/אתמול/.test(t)) return { date: addDays(DEMO_TODAY, -1) };
    if (/השבוע|שבוע אחרון|בשבוע האחרון/.test(t)) return { startDate: addDays(DEMO_TODAY, -6), endDate: DEMO_TODAY };
    if (/החודש|בחודש הזה|מאי/.test(t)) return { startDate: "2026-05-01", endDate: "2026-05-31" };
    return {};
  }

  function detectCurrencyTerms(text) {
    const t = normalizeHebrewText(text).toLowerCase();
    const currencies = [];
    const add = (currency) => { if (currencies.indexOf(currency) < 0) currencies.push(currency); };
    if (/שקל|שקלים|ש״ח|שח|₪|ils/.test(t)) add("ILS");
    if (/דולר|דולרים|usd/.test(t)) add("USD");
    if (/אירו|יורו|eur/.test(t)) add("EUR");
    if (/פאונד|ליש"ט|gbp/.test(t)) add("GBP");
    return currencies;
  }

  function extractReference(text) {
    const match = normalizeHebrewText(text).match(/\b(?:CHK|SAV|MRT|INV|CCD|FXW|DEMO)?REF?[A-Z0-9-]{6,}\b/i);
    return match ? match[0].toUpperCase() : null;
  }

  function extractTransactionFilters(text, state) {
    const t = normalizeHebrewText(text);
    const lower = t.toLowerCase();
    const amount = extractAmount(t);
    const products = detectProductTypes(t);
    const currencies = detectCurrencyTerms(t);
    const filters = Object.assign({}, extractDateFilter(t), {
      productTypes: products,
      productType: products.length === 1 ? products[0] : null,
      searchText: "",
      originalText: t
    });

    if (/חיוב|חיובים|קניות|משיכה|תשלום/.test(lower) && !/זיכוי/.test(lower)) filters.direction = "debit";
    if (/זיכוי|זיכויים|החזר|refund/.test(lower)) filters.direction = "credit";
    if (/מעל|יותר מ|גדול מ/.test(lower) && amount) filters.minAmount = amount.amount;
    else if (/מתחת|פחות מ|קטן מ/.test(lower) && amount) filters.maxAmount = amount.amount;
    else if (amount && /בסך|סכום|של|בדיוק/.test(lower)) filters.amount = amount.amount;
    if (amount && !filters.currency && amount.currency) filters.currency = amount.currency;
    if (currencies.length === 1) filters.currency = currencies[0];
    if (currencies.length > 1) {
      filters.sourceCurrency = currencies[0];
      filters.targetCurrency = currencies[1];
    }

    const reference = extractReference(t);
    if (reference) filters.reference = reference;

    const accountMatch = t.match(/\b(410\d{3})\b/);
    if (accountMatch) filters.accountId = accountMatch[1];

    if (/כספומט|atm/.test(lower)) filters.channel = "ATM";
    if (/סניף|branch/.test(lower)) filters.channel = "BRANCH";
    if (/ערוץ כרטיס|card channel/.test(lower)) filters.channel = "CARD";
    if (/דלק|fuel/.test(lower)) filters.merchantCategory = "FUEL";
    if (/מסעד|קפה|dining|restaurant/.test(lower)) filters.merchantCategory = "DINING";
    if (/קניות|shopping/.test(lower)) filters.merchantCategory = "SHOPPING";

    const symbol = t.match(/\b(AAPL|MSFT|SCHD|EISL|VXUS|BND)\b/i);
    if (symbol) filters.instrumentSymbol = symbol[1].toUpperCase();

    const aliases = [
      { pattern: /שופרסל|shufersal/i, value: "Shufersal" },
      { pattern: /בוקינג|booking/i, value: "Booking.com" },
      { pattern: /פז\b|paz/i, value: "Paz" },
      { pattern: /לנדוור|landwer|קפה/i, value: "Cafe Landwer" },
      { pattern: /חשמל|iec|חברת החשמל/i, value: "IEC" },
      { pattern: /משכורת|שכר|salary/i, value: "Salary" },
      { pattern: /טרמינל|terminal x/i, value: "Terminal X" }
    ];
    for (const alias of aliases) {
      if (alias.pattern.test(t)) {
        filters.searchText = alias.value;
        if (alias.value === "Booking.com") filters.productType = "credit_card";
        break;
      }
    }

    if (!filters.searchText) {
      const afterWith = lower.match(/(?:עם|מול|אצל|מבית|מב|מ)\s+([^?.,!]+)/);
      if (afterWith && afterWith[1]) filters.searchText = afterWith[1].trim();
    }

    if (/אחרון|האחרון|אחרונה|האחרונה/.test(lower)) filters.limit = 1;
    return filters;
  }

  function transactionAmount(tx) {
    if (typeof tx.amount === "number") return tx.amount;
    if (typeof tx.billed_amount_ils === "number") return tx.billed_amount_ils;
    if (typeof tx.net_amount === "number") return tx.net_amount;
    if (typeof tx.gross_amount === "number") return tx.gross_amount;
    if (typeof tx.source_amount === "number") return tx.source_amount;
    if (typeof tx.target_amount === "number") return tx.target_amount;
    return 0;
  }

  function transactionCurrency(tx) {
    return tx.currency || tx.source_currency || tx.target_currency || "ILS";
  }

  function normalizeComparable(value) {
    return valueToText(value).toLowerCase().replace(/[.\-_/]/g, " ");
  }

  function collectTransactions(data, state) {
    const bankData = data || BANK_DEMO_DATA;
    const maps = [
      ["checking", bankData.checking_transactions],
      ["savings", bankData.savings_transactions],
      ["mortgage", bankData.mortgage_transactions],
      ["investments", bankData.investment_transactions],
      ["credit_card", bankData.credit_card_transactions],
      ["foreign_currency", bankData.foreign_currency_transactions]
    ];
    const rows = [];
    for (const pair of maps) {
      const productType = pair[0];
      const txMap = pair[1] || {};
      for (const tx of Object.values(txMap)) {
        rows.push(Object.assign({ productType }, tx));
      }
    }
    if (state && state.simulatedChanges) {
      for (const change of state.simulatedChanges) {
        if (change.transaction) rows.push(Object.assign({}, change.transaction));
      }
    }
    return rows;
  }

  function searchTransactions(customerId, filters, data, state) {
    const bankData = data || BANK_DEMO_DATA;
    const accounts = getCustomerAccounts(customerId, bankData);
    const allowedAccounts = accounts.map((account) => String(account.account_id));
    const productTypes = filters.productTypes && filters.productTypes.length ? filters.productTypes : (filters.productType ? [filters.productType] : []);
    const search = normalizeComparable(filters.searchText || filters.freeText || "");

    const matches = collectTransactions(bankData, state).filter((tx) => {
      if (allowedAccounts.indexOf(String(tx.account_id)) < 0) return false;
      if (filters.accountId && String(tx.account_id) !== String(filters.accountId)) return false;
      if (productTypes.length && productTypes.indexOf(tx.productType) < 0) return false;
      if (filters.date && tx.value_date !== filters.date) return false;
      if (filters.startDate && tx.value_date < filters.startDate) return false;
      if (filters.endDate && tx.value_date > filters.endDate) return false;
      if (filters.direction && valueToText(tx.direction || (tx.productType === "mortgage" ? "debit" : "")).toLowerCase() !== filters.direction) return false;
      const amount = Math.abs(transactionAmount(tx));
      if (typeof filters.minAmount === "number" && amount <= filters.minAmount) return false;
      if (typeof filters.maxAmount === "number" && amount >= filters.maxAmount) return false;
      if (typeof filters.amount === "number" && Math.abs(amount - filters.amount) > 0.01) return false;
      if (filters.currency) {
        const currencies = [tx.currency, tx.source_currency, tx.target_currency].filter(Boolean).map((c) => valueToText(c).toUpperCase());
        if (currencies.indexOf(filters.currency.toUpperCase()) < 0) return false;
      }
      if (filters.sourceCurrency && valueToText(tx.source_currency).toUpperCase() !== filters.sourceCurrency.toUpperCase()) return false;
      if (filters.targetCurrency && valueToText(tx.target_currency).toUpperCase() !== filters.targetCurrency.toUpperCase()) return false;
      if (filters.channel && valueToText(tx.channel).toUpperCase() !== filters.channel.toUpperCase()) return false;
      if (filters.status && valueToText(tx.status).toUpperCase() !== filters.status.toUpperCase()) return false;
      if (filters.reference && normalizeComparable(tx.reference).indexOf(normalizeComparable(filters.reference)) < 0) return false;
      if (filters.merchantCategory && valueToText(tx.merchant_category).toUpperCase() !== filters.merchantCategory.toUpperCase()) return false;
      if (filters.instrumentSymbol && valueToText(tx.instrument_symbol).toUpperCase() !== filters.instrumentSymbol.toUpperCase()) return false;
      if (search) {
        const haystack = [
          tx.description,
          DESCRIPTION_HEBREW[tx.description],
          tx.counterparty_name,
          COUNTERPARTY_HEBREW[tx.counterparty_name],
          tx.merchant_name,
          tx.merchant_category,
          tx.transaction_type,
          tx.reference,
          tx.instrument_symbol,
          tx.source_currency,
          tx.target_currency
        ].map(normalizeComparable).join(" ");
        if (haystack.indexOf(search) < 0) return false;
      }
      return true;
    }).sort((a, b) => valueToText(b.booked_at || b.value_date).localeCompare(valueToText(a.booked_at || a.value_date)));

    if (!matches.length && filters.direction && (filters.searchText || filters.freeText)) {
      const relaxed = Object.assign({}, filters);
      delete relaxed.direction;
      const relaxedMatches = searchTransactions(customerId, relaxed, bankData, state);
      relaxedMatches.relaxedDirection = true;
      return relaxedMatches;
    }

    if (filters.limit) return matches.slice(0, filters.limit);
    return matches;
  }

  function formatMoney(amount, currency) {
    const value = Number(amount || 0);
    const symbol = currency === "ILS" ? "₪" : currency === "USD" ? "$" : currency === "EUR" ? "€" : currency === "GBP" ? "£" : `${currency} `;
    const formatted = value.toLocaleString("he-IL", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
    return currency === "ILS" || currency === "USD" || currency === "EUR" || currency === "GBP" ? `${symbol}${formatted}` : `${formatted} ${currency}`;
  }

  function formatDate(dateString) {
    if (!dateString) return "ללא תאריך";
    const parts = dateString.slice(0, 10).split("-");
    if (parts.length !== 3) return dateString;
    return `${parts[2]}/${parts[1]}/${parts[0]}`;
  }

  function directionHebrew(direction, productType) {
    if (productType === "mortgage") return "תשלום";
    if (direction === "credit") return "זיכוי";
    if (direction === "debit") return "חיוב";
    return "פעולה";
  }

  function descriptionHebrew(tx) {
    return DESCRIPTION_HEBREW[tx.description] || tx.description || tx.transaction_type || "פעולה בנקאית";
  }

  function partyHebrew(tx) {
    return tx.merchant_name || COUNTERPARTY_HEBREW[tx.counterparty_name] || tx.counterparty_name || tx.instrument_symbol || "";
  }

  function formatTransactionList(transactions, channelType) {
    if (!transactions || !transactions.length) {
      return "לא מצאתי פעולות שמתאימות לחיפוש הזה. אפשר לנסות חיפוש רחב יותר, למשל לפי חודש, מוצר או בית עסק.";
    }
    const limit = channelType === "voice" ? 3 : 5;
    const rows = transactions.slice(0, limit);
    const lines = rows.map((tx, idx) => {
      const product = productLabel(tx.productType);
      const dir = directionHebrew(tx.direction || (tx.productType === "mortgage" ? "debit" : ""), tx.productType);
      const amount = tx.productType === "foreign_currency"
        ? `${formatMoney(tx.source_amount, tx.source_currency)} ל-${formatMoney(tx.target_amount, tx.target_currency)}`
        : formatMoney(transactionAmount(tx), transactionCurrency(tx));
      const party = partyHebrew(tx);
      const partyText = party ? `, ${party}` : "";
      if (channelType === "voice") {
        return `${formatDate(tx.value_date)}: ${dir} ב${product} בסך ${amount}${partyText}`;
      }
      return `${idx + 1}. ${formatDate(tx.value_date)} - ${product} - ${dir} ${amount} - ${descriptionHebrew(tx)}${partyText} - אסמכתא ${tx.reference || tx.transaction_id || "ללא"}`;
    });
    const opening = channelType === "voice" ? "מצאתי את הפעולות האחרונות:" : (transactions.length === 1 ? "מצאתי פעולה אחת:" : `מצאתי ${transactions.length} פעולות:`);
    const more = channelType === "text" && transactions.length > limit ? "\nרוצה שאציג עוד פעולות?" : "";
    return `${opening}\n${lines.join("\n")}${more}`;
  }

  function createDeepLink(action, customerId, accountId, productType) {
    const safeAction = encodeURIComponent(action || "banking");
    const safeCustomer = encodeURIComponent(normalizeCustomerId(customerId));
    const safeAccount = encodeURIComponent(accountId || "all");
    const safeProduct = encodeURIComponent(productType || "all");
    return {
      web: `https://mock.leumi.test/app/${safeAction}?customerId=${safeCustomer}&accountId=${safeAccount}&product=${safeProduct}`,
      mobile: `leumi-demo://${safeAction}?accountId=${safeAccount}&product=${safeProduct}`
    };
  }

  function appAlternativeMessage(state, action, accountId, productType) {
    if (state.channelType === "voice") return "אפשר לבצע את הפעולה גם באפליקציה, אבל אני אעזור לך כאן.";
    const links = createDeepLink(action, state.customerId, accountId || state.selectedAccountId || "all", productType || state.selectedProductType || "all");
    return `אפשר לבצע את הפעולה גם באפליקציה: ${links.web}\nקישור מובייל לדמו: ${links.mobile}`;
  }

  function getStaticProductInfo(accountId, productType, data) {
    const record = getProductRecord(accountId, productType, data);
    if (!record) return null;
    return record;
  }

  function formatBooleanHebrew(value) {
    return value ? "כן" : "לא";
  }

  function formatHoldings(holdings) {
    return (holdings || []).map((holding) => `${holding.symbol}: ${holding.units} יחידות, שווי ${formatMoney(holding.market_value, "ILS")}`).join("; ");
  }

  function formatFxWallets(wallets) {
    return (wallets || []).map((wallet) => `${wallet.currency}: ${formatMoney(wallet.available_balance, wallet.currency)}`).join(", ");
  }

  function formatProductInfo(accountId, productType, data, channelType) {
    const record = getStaticProductInfo(accountId, productType, data);
    if (!record) return `לא מצאתי מוצר ${productLabel(productType)} בחשבון הזה.`;
    if (productType === "checking") {
      const short = `בעובר ושב היתרה הנוכחית היא ${formatMoney(record.current_balance, "ILS")}, והיתרה הזמינה היא ${formatMoney(record.available_balance, "ILS")}.`;
      if (channelType === "voice") return short;
      return [
        short,
        `יתרת ספרים: ${formatMoney(record.ledger_balance, "ILS")}`,
        `מסגרת חריגה: ${formatMoney(record.overdraft_limit, "ILS")}`,
        `דמי ניהול חודשיים: ${formatMoney(record.monthly_fee, "ILS")}`,
        `הפקדת משכורת פעילה: ${formatBooleanHebrew(record.direct_deposit_enabled)}`,
        `כרטיס דביט מסתיים ב-${record.debit_card_last4}`,
        `תאריכי דוח: ${formatDate(record.last_statement_date)} עד ${formatDate(record.next_statement_date)}`,
        `IBAN: ${record.iban}`
      ].join("\n");
    }
    if (productType === "savings") {
      const short = `בחיסכון היתרה היא ${formatMoney(record.current_balance, "ILS")}, והריבית היא ${record.interest_rate}% בשנה.`;
      if (channelType === "voice") return short;
      return [
        short,
        `יתרה זמינה: ${formatMoney(record.available_balance, "ILS")}`,
        `תדירות צבירת ריבית: ${translateValue(record.compounding_frequency)}`,
        `מועד סיום: ${translateValue(record.maturity_date)}`,
        `הפקדה חודשית: ${formatMoney(record.monthly_contribution, "ILS")}`,
        `ריבית שנצברה מתחילת השנה: ${formatMoney(record.accrued_interest_ytd, "ILS")}`,
        `שם היעד: ${translateValue(record.goal_name)}`
      ].join("\n");
    }
    if (productType === "mortgage") {
      const short = `במשכנתא נותרו ${formatMoney(record.outstanding_principal, "ILS")}. התשלום הבא הוא ${formatMoney(record.monthly_payment, "ILS")} בתאריך ${formatDate(record.next_payment_date)}.`;
      if (channelType === "voice") return short;
      return [
        short,
        `קרן מקורית: ${formatMoney(record.original_principal, "ILS")}`,
        `ריבית: ${record.interest_rate}% (${translateValue(record.rate_type)})`,
        `תקופה: ${record.term_months} חודשים`,
        `יתרת נאמנות: ${formatMoney(record.escrow_balance, "ILS")}`,
        `מועד סיום: ${formatDate(record.maturity_date)}`,
        `LTV: ${record.loan_to_value_pct}%`,
        `סטטוס פיגור: ${translateValue(record.delinquency_status)}`,
        `כתובת נכס: ${record.property_address ? `${record.property_address.line1}, ${record.property_address.city}` : "לא זמין"}`
      ].join("\n");
    }
    if (productType === "investments") {
      const short = `שווי תיק ההשקעות הוא ${formatMoney(record.portfolio_value, "ILS")}, מתוכו מזומן ${formatMoney(record.cash_position, "ILS")}.`;
      if (channelType === "voice") return short;
      return [
        short,
        `רמת סיכון: ${translateValue(record.risk_level)}`,
        `יועץ: ${record.advisor_name}`,
        `דמי ניהול: ${record.management_fee_pct}%`,
        `רווח ממומש מתחילת השנה: ${formatMoney(record.realized_pnl_ytd, "ILS")}`,
        `רווח לא ממומש: ${formatMoney(record.unrealized_pnl, "ILS")}`,
        `סגנון חשבון: ${translateValue(record.account_style)}`,
        `אחזקות: ${formatHoldings(record.holdings)}`
      ].join("\n");
    }
    if (productType === "credit_card") {
      const short = `בכרטיס האשראי היתרה לחיוב היא ${formatMoney(record.current_balance, "ILS")}, והאשראי הפנוי הוא ${formatMoney(record.available_credit, "ILS")}.`;
      if (channelType === "voice") return short;
      return [
        short,
        `מסגרת אשראי: ${formatMoney(record.credit_limit, "ILS")}`,
        `ריבית שנתית: ${record.apr}%`,
        `יתרת דוח: ${formatMoney(record.statement_balance, "ILS")}`,
        `מינימום לתשלום: ${formatMoney(record.minimum_payment_due, "ILS")}`,
        `מועד תשלום: ${formatDate(record.payment_due_date)}`,
        `נקודות: ${record.rewards_points.toLocaleString("he-IL")}`,
        `משתמשים מורשים: ${(record.authorized_users || []).join(", ") || "אין"}`,
        `מותג כרטיס: ${record.card_network}`,
        `מספר מוסתר: ${record.card_number_masked}`
      ].join("\n");
    }
    if (productType === "foreign_currency") {
      const trade = record.last_fx_trade || {};
      const short = `בארנק המט״ח יש ${formatFxWallets(record.fx_wallets)}.`;
      if (channelType === "voice") return short;
      return [
        short,
        `מטבע ראשי: ${record.primary_currency}`,
        `מרווח המרה: ${record.exchange_margin_bps} נקודות בסיס`,
        `כרטיס מקושר מסתיים ב-${record.linked_card_last4}`,
        `העברות בינלאומיות פעילות: ${formatBooleanHebrew(record.international_wire_enabled)}`,
        `IBAN: ${record.iban}`,
        `עסקת מט״ח אחרונה: ${formatDate(trade.trade_date)} - ${formatMoney(trade.sold_amount, trade.from_currency)} ל-${formatMoney(trade.bought_amount, trade.to_currency)} בשער ${trade.rate}`
      ].join("\n");
    }
    return "לא מצאתי מידע למוצר הזה.";
  }

  function productInfoTargets(action, state, data) {
    const accounts = state.customerAccounts && state.customerAccounts.length ? state.customerAccounts : getCustomerAccounts(state.customerId, data);
    const productTypes = action.productTypes && action.productTypes.length ? action.productTypes : [];
    const text = action.text || "";
    const lower = normalizeHebrewText(text).toLowerCase();
    if (!productTypes.length) {
      if (/נקודות|מסגרת|אשראי פנוי/.test(lower)) productTypes.push("credit_card");
      else if (/שווי|תיק/.test(lower)) productTypes.push("investments");
      else if (/מטבעות|ארנק|מט["׳״']?ח/.test(lower)) productTypes.push("foreign_currency");
      else if (/כמה נשאר|משכנתא|תשלום הבא/.test(lower)) productTypes.push("mortgage");
    }

    const candidates = [];
    for (const account of accounts) {
      const available = getProductsForAccount(account.account_id, data);
      for (const productType of available) {
        if (productTypes.length && productTypes.indexOf(productType) < 0) continue;
        candidates.push({ account, productType });
      }
    }

    if (!productTypes.length && /יתרה|כמה כסף|פנוי/.test(lower)) {
      return candidates.filter((candidate) => ["checking", "savings", "credit_card", "foreign_currency", "investments", "mortgage"].indexOf(candidate.productType) >= 0);
    }
    return candidates;
  }

  function findProductAccounts(customerId, productType, data) {
    return getCustomerAccounts(customerId, data).filter((account) => getProductsForAccount(account.account_id, data).indexOf(productType) >= 0);
  }

  function productFromPhrase(text, prefixRegexes) {
    const t = normalizeHebrewText(text).toLowerCase();
    for (const item of prefixRegexes) {
      if (item.pattern.test(t)) return item.productType;
    }
    return null;
  }

  function parseTransferIntent(text, previous) {
    const t = normalizeHebrewText(text);
    const lower = t.toLowerCase();
    const prior = previous || {};
    const amount = extractAmount(t) || (prior.amount ? { amount: prior.amount, currency: prior.currency || "ILS" } : null);
    const transfer = Object.assign({}, prior, {
      amount: amount ? amount.amount : prior.amount,
      currency: amount ? amount.currency : prior.currency || "ILS",
      rawText: [prior.rawText, t].filter(Boolean).join(" ").trim()
    });

    const source = productFromPhrase(lower, [
      { pattern: /מהעו["׳״']?ש|מעובר ושב|מהחשבון|מתוך העו/, productType: "checking" },
      { pattern: /מהחיסכון|מחיסכון|מהפיקדון|מפיקדון/, productType: "savings" },
      { pattern: /מההשקעות|מתיק ההשקעות|מהתיק/, productType: "investments" },
      { pattern: /ממט["׳״']?ח|מארנק|מהארנק|מדולר|מאירו|מיורו/, productType: "foreign_currency" }
    ]);
    const destination = productFromPhrase(lower, [
      { pattern: /לעו["׳״']?ש|לעובר ושב|לחשבון שלי|אל החשבון/, productType: "checking" },
      { pattern: /לחיסכון|לחסכון|לפיקדון|לפקדון/, productType: "savings" },
      { pattern: /להשקעות|לתיק ההשקעות|לתיק|לניירות/, productType: "investments" },
      { pattern: /למשכנתא|אל המשכנתא/, productType: "mortgage" },
      { pattern: /לכרטיס|לכרטיס האשראי|לאשראי/, productType: "credit_card" },
      { pattern: /למט["׳״']?ח|לארנק|לדולר|לדולרים|לאירו|ליורו|לקנות דולר|לקנות אירו|לקנות יורו/, productType: "foreign_currency" }
    ]);

    if (source) transfer.sourceProductType = source;
    if (destination) transfer.destinationProductType = destination;

    if (/לשלם|שלם|תשלום/.test(lower) && /משכנתא/.test(lower)) transfer.destinationProductType = "mortgage";
    if (/לשלם|שלם|תשלום/.test(lower) && /כרטיס|אשראי/.test(lower)) transfer.destinationProductType = "credit_card";
    if (/תמשוך|משיכה|למשוך/.test(lower) && /חיסכון|חסכון/.test(lower)) {
      transfer.sourceProductType = "savings";
      transfer.destinationProductType = transfer.destinationProductType || "checking";
    }
    if (/תמשוך|משיכה|למשוך/.test(lower) && /השקעות|תיק/.test(lower)) {
      transfer.sourceProductType = "investments";
      transfer.destinationProductType = transfer.destinationProductType || "checking";
    }
    if (/תעביר|העברה|להעביר/.test(lower) && /להשקעות|לתיק/.test(lower)) transfer.destinationProductType = "investments";
    if (/לקנות דולר|דולר|usd/.test(lower) && /לקנות|קנה|תקנה/.test(lower)) {
      transfer.destinationProductType = "foreign_currency";
      transfer.targetCurrency = "USD";
      transfer.sourceProductType = transfer.sourceProductType || "checking";
    }
    if (/לקנות אירו|לקנות יורו|אירו|יורו|eur/.test(lower) && /לקנות|קנה|תקנה/.test(lower)) {
      transfer.destinationProductType = "foreign_currency";
      transfer.targetCurrency = "EUR";
      transfer.sourceProductType = transfer.sourceProductType || "checking";
    }
    if (/המרה|להמיר/.test(lower)) {
      transfer.sourceProductType = "foreign_currency";
      transfer.destinationProductType = "foreign_currency";
      const currencies = detectCurrencyTerms(lower).filter((currency) => currency !== "ILS" || /שקל|₪|ils/.test(lower));
      if (currencies[0]) transfer.sourceCurrency = currencies[0];
      if (currencies[1]) transfer.targetCurrency = currencies[1];
    }
    if (transfer.destinationProductType === "foreign_currency" && !transfer.targetCurrency) {
      if (transfer.currency && transfer.currency !== "ILS") transfer.targetCurrency = transfer.currency;
      else if (/דולר|usd/.test(lower)) transfer.targetCurrency = "USD";
      else if (/אירו|יורו|eur/.test(lower)) transfer.targetCurrency = "EUR";
    }
    return transfer;
  }

  function availableBalanceForProduct(record, productType, currency) {
    if (!record) return 0;
    if (productType === "investments") return Number(record.cash_position || 0);
    if (productType === "foreign_currency") {
      const wallet = (record.fx_wallets || []).find((w) => w.currency === currency);
      return wallet ? Number(wallet.available_balance || 0) : 0;
    }
    return Number(record.available_balance !== undefined ? record.available_balance : record.current_balance || 0);
  }

  function resolveTransferEndpoint(state, transfer, side, data) {
    const productType = side === "source" ? transfer.sourceProductType : transfer.destinationProductType;
    if (!productType) return { error: side === "source" ? "מאיזה מוצר תרצה להעביר את הכסף?" : "לאן תרצה להעביר את הכסף?" };
    const accounts = findProductAccounts(state.customerId, productType, data);
    if (!accounts.length) return { error: `לא מצאתי אצלך מוצר ${productLabel(productType)} פעיל.` };
    const explicitAccountId = side === "source" ? transfer.sourceAccountId : transfer.destinationAccountId;
    if (explicitAccountId) {
      const explicit = accounts.find((account) => String(account.account_id) === String(explicitAccountId));
      if (explicit) return { productType, accountId: String(explicit.account_id), account: explicit, record: getProductRecord(explicit.account_id, productType, data) };
    }
    if (accounts.length === 1) return { productType, accountId: String(accounts[0].account_id), account: accounts[0], record: getProductRecord(accounts[0].account_id, productType, data) };
    const selected = state.selectedAccountId ? accounts.find((account) => String(account.account_id) === String(state.selectedAccountId)) : null;
    if (selected) return { productType, accountId: String(selected.account_id), account: selected, record: getProductRecord(selected.account_id, productType, data) };
    return { needsAccountChoice: true, accounts, productType, error: `מצאתי כמה חשבונות עם ${productLabel(productType)}. באיזה חשבון להשתמש?\n${formatAccountSelection(accounts)}` };
  }

  function sourceChoicesForPayment(state, data) {
    const choices = [];
    for (const productType of ["checking", "savings"]) {
      for (const account of findProductAccounts(state.customerId, productType, data)) {
        choices.push({ productType, account });
      }
    }
    return choices;
  }

  function formatTransferSourceSelection(choices) {
    const lines = choices.map((choice, idx) => `${idx + 1}. ${productLabel(choice.productType)} - ${accountDisplayName(choice.account)}`);
    return `מאיזה חשבון תרצה לשלם? אפשר לבחור מספר מהרשימה:\n${lines.join("\n")}`;
  }

  function resolveTransferSourceChoice(text, choices) {
    const normalized = normalizeHebrewText(text).toLowerCase();
    const numberMatch = normalized.match(/(?:^|\D)(\d{1,2})(?:\D|$)/);
    if (numberMatch) {
      const index = Number(numberMatch[1]) - 1;
      if (choices[index]) return choices[index];
    }
    const products = detectProductTypes(normalized);
    for (const productType of products) {
      const matches = choices.filter((choice) => choice.productType === productType);
      if (matches.length === 1) return matches[0];
    }
    for (const choice of choices) {
      const account = resolveAccountSelection(text, [choice.account]);
      if (account) return choice;
    }
    return null;
  }

  function demoRate(sourceCurrency, targetCurrency, data) {
    if (sourceCurrency === targetCurrency) return { rate: 1, demo: false };
    const fxTransactions = Object.values((data || BANK_DEMO_DATA).foreign_currency_transactions || {});
    const exact = fxTransactions.find((tx) => tx.source_currency === sourceCurrency && tx.target_currency === targetCurrency && tx.fx_rate);
    if (exact) return { rate: Number(exact.fx_rate), demo: false };
    const reverse = fxTransactions.find((tx) => tx.source_currency === targetCurrency && tx.target_currency === sourceCurrency && tx.fx_rate);
    if (reverse && Number(reverse.fx_rate)) return { rate: 1 / Number(reverse.fx_rate), demo: false };
    const defaults = {
      "ILS:USD": 0.27,
      "USD:ILS": 3.7,
      "ILS:EUR": 0.24,
      "EUR:ILS": 4.16,
      "USD:EUR": 0.89,
      "EUR:USD": 1.12,
      "ILS:GBP": 0.21,
      "GBP:ILS": 4.75
    };
    return { rate: defaults[`${sourceCurrency}:${targetCurrency}`] || 1, demo: true };
  }

  function validateTransfer(source, destination, amountInfo) {
    if (!source || !source.record) return { ok: false, message: "לא מצאתי את מוצר המקור להעברה." };
    if (!destination || !destination.record) return { ok: false, message: "לא מצאתי את מוצר היעד להעברה." };
    if (!amountInfo || !Number.isFinite(Number(amountInfo.amount)) || Number(amountInfo.amount) <= 0) return { ok: false, message: "איזה סכום תרצה להעביר?" };
    const balance = availableBalanceForProduct(source.record, source.productType, amountInfo.sourceCurrency || amountInfo.currency || "ILS");
    const required = Number(amountInfo.sourceAmount || amountInfo.amount);
    if (["checking", "savings", "investments", "foreign_currency"].indexOf(source.productType) >= 0 && balance + 0.00001 < required) {
      return { ok: false, message: `אין מספיק יתרה זמינה ב${productLabel(source.productType)}. היתרה הזמינה היא ${formatMoney(balance, amountInfo.sourceCurrency || amountInfo.currency || "ILS")}.` };
    }
    return { ok: true };
  }

  function changeBalance(record, productType, delta, currency) {
    if (!record) return;
    if (productType === "checking" || productType === "savings") {
      record.current_balance = Number((Number(record.current_balance || 0) + delta).toFixed(2));
      record.available_balance = Number((Number(record.available_balance || 0) + delta).toFixed(2));
      if (record.ledger_balance !== undefined) record.ledger_balance = Number((Number(record.ledger_balance || 0) + delta).toFixed(2));
    }
    if (productType === "investments") {
      record.cash_position = Number((Number(record.cash_position || 0) + delta).toFixed(2));
      record.portfolio_value = Number((Number(record.portfolio_value || 0) + delta).toFixed(2));
    }
    if (productType === "foreign_currency") {
      const wallet = (record.fx_wallets || []).find((w) => w.currency === currency);
      if (wallet) {
        wallet.balance = Number((Number(wallet.balance || 0) + delta).toFixed(2));
        wallet.available_balance = Number((Number(wallet.available_balance || 0) + delta).toFixed(2));
      }
    }
    if (productType === "mortgage") {
      record.outstanding_principal = Math.max(0, Number((Number(record.outstanding_principal || 0) - Math.abs(delta)).toFixed(2)));
    }
    if (productType === "credit_card") {
      record.current_balance = Math.max(0, Number((Number(record.current_balance || 0) - Math.abs(delta)).toFixed(2)));
      record.available_credit = Number((Number(record.credit_limit || 0) - Number(record.current_balance || 0)).toFixed(2));
    }
  }

  function buildTransferAmounts(transfer, source, destination, data) {
    const amount = Number(transfer.amount);
    let sourceCurrency = transfer.currency || "ILS";
    let targetCurrency = transfer.currency || "ILS";
    let sourceAmount = amount;
    let targetAmount = amount;
    let rateInfo = { rate: 1, demo: false };

    if (destination.productType === "foreign_currency" && source.productType !== "foreign_currency") {
      sourceCurrency = "ILS";
      targetCurrency = transfer.targetCurrency || (transfer.currency !== "ILS" ? transfer.currency : "USD");
      rateInfo = demoRate(sourceCurrency, targetCurrency, data);
      if (transfer.currency === targetCurrency && targetCurrency !== "ILS") {
        targetAmount = amount;
        sourceAmount = Number((amount / rateInfo.rate).toFixed(2));
      } else {
        sourceAmount = amount;
        targetAmount = Number((amount * rateInfo.rate).toFixed(2));
      }
    } else if (source.productType === "foreign_currency" && destination.productType !== "foreign_currency") {
      sourceCurrency = transfer.sourceCurrency || (transfer.currency !== "ILS" ? transfer.currency : "USD");
      targetCurrency = "ILS";
      rateInfo = demoRate(sourceCurrency, targetCurrency, data);
      sourceAmount = amount;
      targetAmount = Number((amount * rateInfo.rate).toFixed(2));
    } else if (source.productType === "foreign_currency" && destination.productType === "foreign_currency") {
      sourceCurrency = transfer.sourceCurrency || transfer.currency || "USD";
      targetCurrency = transfer.targetCurrency || "EUR";
      rateInfo = demoRate(sourceCurrency, targetCurrency, data);
      sourceAmount = amount;
      targetAmount = Number((amount * rateInfo.rate).toFixed(2));
    }
    return { sourceAmount, targetAmount, sourceCurrency, targetCurrency, rate: rateInfo.rate, demoRate: rateInfo.demo };
  }

  function simulateTransfer(context, transfer) {
    const state = context.bankDemo;
    const data = getData(context);
    const source = transfer.source;
    const destination = transfer.destination;
    const amounts = transfer.amounts;
    const timestamp = Date.now();
    const reference = `DEMO-${timestamp}`;

    changeBalance(source.record, source.productType, -Math.abs(amounts.sourceAmount), amounts.sourceCurrency);
    if (["mortgage", "credit_card"].indexOf(destination.productType) >= 0) {
      changeBalance(destination.record, destination.productType, Math.abs(amounts.targetAmount), amounts.targetCurrency);
    } else {
      changeBalance(destination.record, destination.productType, Math.abs(amounts.targetAmount), amounts.targetCurrency);
    }

    const transaction = {
      productType: source.productType,
      account_id: Number(source.accountId),
      transaction_id: reference,
      transaction_sequence: timestamp,
      booked_at: DEMO_TODAY_TIME,
      value_date: DEMO_TODAY,
      transaction_type: destination.productType === "mortgage" ? "demo_mortgage_payment" : destination.productType === "credit_card" ? "demo_card_payment" : "demo_transfer",
      direction: "debit",
      currency: amounts.sourceCurrency,
      amount: amounts.sourceAmount,
      channel: "COGNIGY_DEMO",
      description: `Demo transfer to ${productLabel(destination.productType)}`,
      counterparty_name: productLabel(destination.productType),
      related_account_id: Number(destination.accountId),
      status: "BOOKED",
      reference
    };

    state.simulatedChanges.push({
      type: "money_movement",
      reference,
      createdAt: DEMO_TODAY_TIME,
      source: { accountId: source.accountId, productType: source.productType, amount: amounts.sourceAmount, currency: amounts.sourceCurrency },
      destination: { accountId: destination.accountId, productType: destination.productType, amount: amounts.targetAmount, currency: amounts.targetCurrency },
      transaction
    });

    return { reference, source, destination, amounts };
  }

  function updatePhoneNumber(context, phoneNumber) {
    const state = context.bankDemo;
    const digits = valueToText(phoneNumber).replace(/\D/g, "");
    if (!/^05\d{8}$/.test(digits)) return { ok: false, message: "מספר הטלפון צריך להיות מספר נייד ישראלי שמתחיל ב-05 וכולל 10 ספרות." };
    const data = getData(context);
    const customer = findCustomer(state.customerId, data);
    customer.phone_number = digits;
    state.customer = customer;
    state.simulatedChanges.push({ type: "phone_update", phone_number: digits, createdAt: DEMO_TODAY_TIME });
    return { ok: true, phoneNumber: digits };
  }

  function changeCreditLimit(context, requestedLimit) {
    const state = context.bankDemo;
    const data = getData(context);
    const amount = Number(requestedLimit);
    if (!Number.isFinite(amount) || amount <= 0) return { ok: false, message: "מה המסגרת החדשה שתרצה לבקש?" };
    const accounts = findProductAccounts(state.customerId, "credit_card", data);
    if (!accounts.length) return { ok: false, message: "לא מצאתי אצלך כרטיס אשראי פעיל בדמו הזה." };
    const account = accounts.length === 1 ? accounts[0] : (state.selectedAccountId ? accounts.find((a) => String(a.account_id) === String(state.selectedAccountId)) : null);
    if (!account) return { ok: false, needsAccountChoice: true, message: `מצאתי כמה כרטיסים. באיזה חשבון להשתמש?\n${formatAccountSelection(accounts)}`, accounts };
    const card = getProductRecord(account.account_id, "credit_card", data);
    const current = Number(card.credit_limit || 0);
    const reference = `DEMO-${Date.now()}`;
    if (amount <= current) {
      card.credit_limit = amount;
      card.available_credit = Number((amount - Number(card.current_balance || 0)).toFixed(2));
      state.simulatedChanges.push({ type: "credit_limit_change", reference, accountId: account.account_id, requestedLimit: amount, status: "APPROVED" });
      return { ok: true, status: "approved", reference, message: `המסגרת עודכנה בדמו ל-${formatMoney(amount, "ILS")}. מספר אישור: ${reference}.` };
    }
    if (amount <= current * 1.2) {
      card.credit_limit = amount;
      card.available_credit = Number((amount - Number(card.current_balance || 0)).toFixed(2));
      state.simulatedChanges.push({ type: "credit_limit_change", reference, accountId: account.account_id, requestedLimit: amount, status: "APPROVED" });
      return { ok: true, status: "approved", reference, message: `הבקשה אושרה בדמו. מסגרת הכרטיס עודכנה ל-${formatMoney(amount, "ILS")}. מספר אישור: ${reference}.` };
    }
    state.simulatedChanges.push({ type: "credit_limit_change", reference, accountId: account.account_id, requestedLimit: amount, status: "MANUAL_REVIEW" });
    return { ok: true, status: "manual_review", reference, message: `הבקשה גבוהה ביותר מ-20% מהמסגרת הנוכחית ולכן הועברה לבדיקה ידנית בדמו. מספר פנייה: ${reference}.` };
  }

  function changeSavingsContribution(context, requestedAmount) {
    const state = context.bankDemo;
    const data = getData(context);
    const amount = Number(requestedAmount);
    if (!Number.isFinite(amount) || amount <= 0) return { ok: false, message: "מה סכום ההפקדה החודשית החדש?" };
    const accounts = findProductAccounts(state.customerId, "savings", data);
    if (!accounts.length) return { ok: false, message: "לא מצאתי אצלך מוצר חיסכון פעיל." };
    const account = accounts.length === 1 ? accounts[0] : (state.selectedAccountId ? accounts.find((a) => String(a.account_id) === String(state.selectedAccountId)) : null);
    if (!account) return { ok: false, needsAccountChoice: true, message: `מצאתי כמה חסכונות. באיזה חשבון להשתמש?\n${formatAccountSelection(accounts)}`, accounts };
    const savings = getProductRecord(account.account_id, "savings", data);
    savings.monthly_contribution = amount;
    const reference = `DEMO-${Date.now()}`;
    state.simulatedChanges.push({ type: "savings_contribution_change", reference, accountId: account.account_id, amount, status: "APPROVED" });
    return { ok: true, reference, amount };
  }

  function isAffirmative(text) {
    return /^(כן|מאשר|מאשרת|אישור|תאשר|בסדר|אוקיי|ok|yes|yep)/i.test(normalizeHebrewText(text));
  }

  function isNegative(text) {
    return /^(לא|בטל|ביטול|עזוב|no|cancel)/i.test(normalizeHebrewText(text));
  }

  function showHelp() {
    return "בדמו הזה אפשר לבדוק יתרות ופרטי מוצרים, לחפש עסקאות, לבצע העברות ותשלומים מדומים, לעדכן טלפון, לשנות מסגרת כרטיס ולעדכן הפקדה חודשית לחיסכון.";
  }

  function extractPhone(text) {
    const match = normalizeHebrewText(text).match(/05[\d\s\-]{8,12}/);
    return match ? match[0].replace(/\D/g, "") : null;
  }

  function detectOtherCustomerRequest(text, state, data) {
    if (!state.authenticated) return false;
    const matches = normalizeHebrewText(text).match(/\b\d{8,9}\b/g) || [];
    const current = normalizeCustomerId(state.customerId);
    return matches.some((id) => {
      const normalized = normalizeCustomerId(id);
      return normalized !== current && !!findCustomer(normalized, data);
    });
  }

  function beginAuthenticatedAction(context, utterance) {
    const state = context.bankDemo;
    const data = getData(context);
    const action = detectIntent(utterance);
    action.text = utterance;

    if (detectOtherCustomerRequest(utterance, state, data)) {
      return ["מטעמי פרטיות אני יכול להציג רק מידע של הלקוח שאומת בשיחה הנוכחית."];
    }

    if (action.category === "help") return [showHelp()];
    if (action.category === "unsupported") return [showHelp()];
    if (action.category === "unknown") return ["לא בטוח שהבנתי. " + showHelp()];

    if (action.category === "service") return handleServiceAction(context, action, utterance);
    if (action.category === "transactions") return handleTransactionAction(context, action, utterance);
    if (action.category === "info") return handleInfoAction(context, action, utterance);
    if (action.category === "money_movement") return handleTransferAction(context, action, utterance);
    return [showHelp()];
  }

  function handleTransactionAction(context, action, utterance) {
    const state = context.bankDemo;
    const data = getData(context);
    const filters = extractTransactionFilters(utterance, state);
    if (state.selectedAccountId && !filters.accountId) filters.accountId = state.selectedAccountId;
    const results = searchTransactions(state.customerId, filters, data, state);
    state.lastTransactionResults = results;
    const productForLink = filters.productType || (filters.productTypes && filters.productTypes[0]) || state.selectedProductType || "all";
    return [appAlternativeMessage(state, "transactions", filters.accountId || state.selectedAccountId || "all", productForLink), formatTransactionList(results, state.channelType)];
  }

  function handleInfoAction(context, action) {
    const state = context.bankDemo;
    const data = getData(context);
    const targets = productInfoTargets(action, state, data);
    if (!targets.length) {
      return ["לא מצאתי מוצר מתאים לחשבון שלך. אפשר לשאול על עובר ושב, חיסכון, משכנתא, השקעות, כרטיס אשראי או מט״ח."];
    }

    const accountIds = Array.from(new Set(targets.map((target) => String(target.account.account_id))));
    if (accountIds.length > 1 && !state.selectedAccountId) {
      state.pendingAction = action;
      state.stage = "account_selection";
      return [formatAccountSelection(state.customerAccounts)];
    }

    const filteredTargets = state.selectedAccountId ? targets.filter((target) => String(target.account.account_id) === String(state.selectedAccountId)) : targets;
    const lines = filteredTargets.map((target) => formatProductInfo(target.account.account_id, target.productType, data, state.channelType));
    const linkProduct = filteredTargets.length === 1 ? filteredTargets[0].productType : "all";
    const linkAccount = filteredTargets.length === 1 ? filteredTargets[0].account.account_id : (state.selectedAccountId || "all");
    return [appAlternativeMessage(state, "info", linkAccount, linkProduct), lines.join("\n\n")];
  }

  function prepareTransferConfirmation(context, transfer) {
    const state = context.bankDemo;
    const data = getData(context);
    const source = resolveTransferEndpoint(state, transfer, "source", data);
    if (source.error && !source.needsAccountChoice) return [source.error];
    if (source.needsAccountChoice) {
      state.pendingAction = { category: "money_movement", action: "transfer", transfer, text: transfer.rawText };
      state.stage = "account_selection";
      return [source.error];
    }
    const destination = resolveTransferEndpoint(state, transfer, "destination", data);
    if (destination.error && !destination.needsAccountChoice) return [destination.error];
    if (destination.needsAccountChoice) {
      state.pendingAction = { category: "money_movement", action: "transfer", transfer, text: transfer.rawText };
      state.stage = "account_selection";
      return [destination.error];
    }

    const amounts = buildTransferAmounts(transfer, source, destination, data);
    const validation = validateTransfer(source, destination, { amount: transfer.amount, currency: transfer.currency, sourceAmount: amounts.sourceAmount, sourceCurrency: amounts.sourceCurrency });
    if (!validation.ok) return [validation.message];

    const confirmation = { type: "money_movement", transfer, source, destination, amounts };
    state.pendingConfirmation = confirmation;
    state.stage = "confirmation";
    const rateNote = amounts.demoRate ? " השתמשתי בשער דמו כי לא נמצא שער מדויק בנתונים." : "";
    const sourceText = `${productLabel(source.productType)} בחשבון ${source.accountId}`;
    const destinationText = `${productLabel(destination.productType)} בחשבון ${destination.accountId}`;
    const amountText = amounts.sourceCurrency === amounts.targetCurrency
      ? formatMoney(amounts.sourceAmount, amounts.sourceCurrency)
      : `${formatMoney(amounts.sourceAmount, amounts.sourceCurrency)} שהם בערך ${formatMoney(amounts.targetAmount, amounts.targetCurrency)}`;
    return [appAlternativeMessage(state, "transfer", source.accountId, source.productType), `לאשר פעולה מדומה בסך ${amountText} מ${sourceText} אל ${destinationText}?${rateNote}\nכתוב כן לאישור או לא לביטול.`];
  }

  function handleTransferAction(context, action, utterance) {
    const state = context.bankDemo;
    const data = getData(context);
    const previous = action.transfer || (state.pendingAction && state.pendingAction.transfer) || {};
    const transfer = parseTransferIntent(utterance, previous);
    action.transfer = transfer;

    if (!transfer.amount) {
      state.pendingAction = action;
      state.stage = "transfer_clarification";
      return ["איזה סכום תרצה להעביר?"];
    }
    if (!transfer.sourceProductType) {
      if (["mortgage", "credit_card"].indexOf(transfer.destinationProductType) >= 0) {
        const choices = sourceChoicesForPayment(state, data);
        if (choices.length === 1) {
          transfer.sourceProductType = choices[0].productType;
          transfer.sourceAccountId = String(choices[0].account.account_id);
        } else if (choices.length > 1) {
          state.pendingAction = action;
          state.pendingSourceChoices = choices;
          state.stage = "transfer_source_selection";
          return [formatTransferSourceSelection(choices)];
        } else {
          return ["כדי לשלם צריך עובר ושב או חיסכון פעיל, ולא מצאתי כזה בחשבונות שלך."];
        }
      }
    }
    if (!transfer.sourceProductType) {
      state.pendingAction = action;
      state.stage = "transfer_clarification";
      return ["מאיזה מוצר תרצה להעביר את הכסף?"];
    }
    if (!transfer.destinationProductType) {
      state.pendingAction = action;
      state.stage = "transfer_clarification";
      return ["לאן תרצה להעביר את הכסף?"];
    }
    return prepareTransferConfirmation(context, transfer);
  }

  function handleServiceAction(context, action, utterance) {
    const state = context.bankDemo;
    const data = getData(context);
    if (action.action === "show_profile") {
      const customer = findCustomer(state.customerId, data);
      return [appAlternativeMessage(state, "profile", "all", "customer"), [
        `שם: ${hebrewFullName(customer)}`,
        `אימייל: ${customer.email}`,
        `טלפון: ${customer.phone_number}`,
        `שפה מועדפת: ${customer.preferred_language}`,
        `לקוח מאז: ${formatDate(customer.customer_since)}`,
        `סגמנט: ${customer.segment}`,
        `סטטוס KYC: ${translateValue(customer.kyc_status)}`
      ].join("\n")];
    }

    if (action.action === "update_phone") {
      const phone = extractPhone(utterance);
      if (!phone) {
        state.pendingAction = action;
        state.stage = "service_update_phone";
        return [appAlternativeMessage(state, "update-phone", "all", "customer"), "מה מספר הטלפון החדש?"];
      }
      state.pendingConfirmation = { type: "update_phone", phoneNumber: phone };
      state.stage = "confirmation";
      return [appAlternativeMessage(state, "update-phone", "all", "customer"), `לאשר עדכון מספר טלפון ל-${phone}? כתוב כן לאישור או לא לביטול.`];
    }

    if (action.action === "change_credit_limit") {
      const amount = extractAmount(utterance);
      if (!amount) {
        state.pendingAction = action;
        state.stage = "service_credit_limit";
        return [appAlternativeMessage(state, "credit-limit", "all", "credit_card"), "מה מסגרת האשראי החדשה שתרצה לבקש?"];
      }
      const result = changeCreditLimit(context, amount.amount);
      if (result.needsAccountChoice) {
        state.pendingAction = action;
        state.stage = "account_selection";
        return [result.message];
      }
      return [appAlternativeMessage(state, "credit-limit", "all", "credit_card"), result.message || result.message];
    }

    if (action.action === "change_savings_contribution") {
      const amount = extractAmount(utterance);
      if (!amount) {
        state.pendingAction = action;
        state.stage = "service_savings_contribution";
        return [appAlternativeMessage(state, "savings-contribution", "all", "savings"), "מה סכום ההפקדה החודשית החדש?"];
      }
      state.pendingConfirmation = { type: "savings_contribution", amount: amount.amount };
      state.stage = "confirmation";
      return [appAlternativeMessage(state, "savings-contribution", "all", "savings"), `לאשר עדכון הפקדה חודשית לחיסכון ל-${formatMoney(amount.amount, "ILS")}? כתוב כן לאישור או לא לביטול.`];
    }
    return [showHelp()];
  }

  function handleConfirmation(context, utterance) {
    const state = context.bankDemo;
    if (isNegative(utterance)) {
      state.pendingConfirmation = null;
      state.stage = "ready";
      return ["ביטלתי את הפעולה. איך אפשר לעזור?"];
    }
    if (!isAffirmative(utterance)) return ["צריך אישור מפורש. כתוב כן לאישור או לא לביטול."];

    const confirmation = state.pendingConfirmation;
    state.pendingConfirmation = null;
    state.stage = "ready";

    if (!confirmation) return ["אין פעולה שממתינה לאישור. איך אפשר לעזור?"];
    if (confirmation.type === "money_movement") {
      const result = simulateTransfer(context, confirmation.transfer ? Object.assign({}, confirmation.transfer, confirmation) : confirmation);
      const amounts = result.amounts;
      const sourceText = `${productLabel(result.source.productType)} בחשבון ${result.source.accountId}`;
      const destinationText = `${productLabel(result.destination.productType)} בחשבון ${result.destination.accountId}`;
      const amountText = amounts.sourceCurrency === amounts.targetCurrency
        ? formatMoney(amounts.sourceAmount, amounts.sourceCurrency)
        : `${formatMoney(amounts.sourceAmount, amounts.sourceCurrency)} שהם ${formatMoney(amounts.targetAmount, amounts.targetCurrency)}`;
      return [`הפעולה בוצעה בדמו בלבד. לא בוצעה שום פעולה בנקאית אמיתית.\n${amountText} הועברו מ${sourceText} אל ${destinationText}.\nמספר אישור: ${result.reference}.`];
    }
    if (confirmation.type === "update_phone") {
      const result = updatePhoneNumber(context, confirmation.phoneNumber);
      if (!result.ok) return [result.message];
      return [`מספר הטלפון עודכן בדמו ל-${result.phoneNumber}. העדכון נשמר רק בשיחה הנוכחית.`];
    }
    if (confirmation.type === "savings_contribution") {
      const result = changeSavingsContribution(context, confirmation.amount);
      if (!result.ok) return [result.message];
      return [`ההפקדה החודשית לחיסכון עודכנה בדמו ל-${formatMoney(result.amount, "ILS")}. מספר אישור: ${result.reference}.`];
    }
    return ["הפעולה אושרה בדמו."];
  }

  function handleAuthenticatedStage(context, utterance) {
    const state = context.bankDemo;
    if (state.stage === "confirmation") return handleConfirmation(context, utterance);

    if (state.stage === "account_selection") {
      const selected = resolveAccountSelection(utterance, state.customerAccounts || []);
      if (!selected) return [formatAccountSelection(state.customerAccounts || [])];
      state.selectedAccountId = String(selected.account_id);
      const pending = state.pendingAction;
      state.stage = "ready";
      if (pending) {
        state.pendingAction = null;
        if (pending.category === "money_movement" && pending.transfer && pending.transfer.amount && pending.transfer.sourceProductType && pending.transfer.destinationProductType) return prepareTransferConfirmation(context, pending.transfer);
        if (pending.category === "money_movement") return handleTransferAction(context, pending, utterance);
        if (pending.category === "info") return handleInfoAction(context, pending, utterance);
        if (pending.category === "transactions") return handleTransactionAction(context, pending, pending.text || utterance);
        if (pending.category === "service") return handleServiceAction(context, pending, utterance);
      }
      return [`בחרתי את ${accountDisplayName(selected)}. איך אפשר לעזור?`];
    }

    if (state.stage === "transfer_clarification") {
      const pending = state.pendingAction || { category: "money_movement", action: "transfer", transfer: {} };
      return handleTransferAction(context, pending, utterance);
    }

    if (state.stage === "transfer_source_selection") {
      const choices = state.pendingSourceChoices || [];
      const selected = resolveTransferSourceChoice(utterance, choices);
      if (!selected) return [formatTransferSourceSelection(choices)];
      const pending = state.pendingAction || { category: "money_movement", action: "transfer", transfer: {} };
      pending.transfer = pending.transfer || {};
      pending.transfer.sourceProductType = selected.productType;
      pending.transfer.sourceAccountId = String(selected.account.account_id);
      state.pendingSourceChoices = null;
      state.stage = "ready";
      return prepareTransferConfirmation(context, pending.transfer);
    }

    if (state.stage === "service_update_phone") {
      const phone = extractPhone(utterance);
      if (!phone) return ["לא הצלחתי לזהות מספר נייד תקין. אנא הקלד מספר שמתחיל ב-05 וכולל 10 ספרות."];
      state.pendingConfirmation = { type: "update_phone", phoneNumber: phone };
      state.stage = "confirmation";
      return [`לאשר עדכון מספר טלפון ל-${phone}? כתוב כן לאישור או לא לביטול.`];
    }

    if (state.stage === "service_credit_limit") {
      const amount = extractAmount(utterance);
      if (!amount) return ["מה מסגרת האשראי החדשה שתרצה לבקש?"];
      state.stage = "ready";
      const result = changeCreditLimit(context, amount.amount);
      return [appAlternativeMessage(state, "credit-limit", "all", "credit_card"), result.message || result.message];
    }

    if (state.stage === "service_savings_contribution") {
      const amount = extractAmount(utterance);
      if (!amount) return ["מה סכום ההפקדה החודשית החדש?"];
      state.pendingConfirmation = { type: "savings_contribution", amount: amount.amount };
      state.stage = "confirmation";
      return [`לאשר עדכון הפקדה חודשית לחיסכון ל-${formatMoney(amount.amount, "ILS")}? כתוב כן לאישור או לא לביטול.`];
    }

    return beginAuthenticatedAction(context, utterance);
  }

  function authenticateOrAsk(context, utterance) {
    const state = context.bankDemo;
    const data = getData(context);

    if (state.stage === "wait_customer_id") {
      const customerId = normalizeCustomerId(utterance);
      if (!/^\d{9}$/.test(customerId)) return ["כדי להמשיך צריך מספר לקוח בן 9 ספרות. מה מספר תעודת הזהות שלך?"];
      const customer = findCustomer(customerId, data);
      if (!customer) return ["לא מצאתי לקוח עם מספר הזהות הזה. אפשר להקליד שוב מספר לקוח בן 9 ספרות?"];
      state.customerId = customerId;
      state.customer = customer;
      state.authAttempts = 0;
      state.stage = "wait_passkey";
      return ["תודה. עכשיו צריך לאמת אותך. מה הקוד האישי שלך?"];
    }

    if (state.stage === "wait_passkey") {
      if (verifyPasskey(state.customerId, utterance, data)) {
        state.authenticated = true;
        state.customer = findCustomer(state.customerId, data);
        state.customerAccounts = getCustomerAccounts(state.customerId, data);
        state.stage = "ready";
        if (state.customerAccounts.length === 1) state.selectedAccountId = String(state.customerAccounts[0].account_id);
        const greeting = `שלום ${hebrewFirstName(state.customer)}, זיהיתי אותך בהצלחה.`;
        const pending = state.pendingInitialUtterance;
        state.pendingInitialUtterance = null;
        if (pending && containsActionRequest(pending)) return [greeting].concat(beginAuthenticatedAction(context, pending));
        if (state.customerAccounts.length > 1) {
          state.stage = "account_selection";
          return [greeting, formatAccountSelection(state.customerAccounts)];
        }
        return [greeting, "איך אפשר לעזור?"];
      }
      state.authAttempts += 1;
      if (state.authAttempts >= 3) {
        state.stage = "locked";
        state.authenticated = false;
        return ["לא הצלחנו לאמת אותך אחרי שלושה ניסיונות. מטעמי אבטחה נסיים את השיחה. אפשר להתחיל מחדש מאוחר יותר."];
      }
      return [`הקוד לא תואם. אפשר לנסות שוב. נותרו ${3 - state.authAttempts} ניסיונות.`];
    }

    if (containsActionRequest(utterance)) state.pendingInitialUtterance = utterance;
    const possibleId = normalizeCustomerId(utterance);
    if (/^\d{9}$/.test(possibleId) && findCustomer(possibleId, data)) {
      state.stage = "wait_customer_id";
      return authenticateOrAsk(context, possibleId);
    }
    state.stage = "wait_customer_id";
    return ["כדי לעזור בפעולות בנקאיות צריך קודם לזהות אותך. מה מספר תעודת הזהות שלך?" ];
  }

  function shouldReset(text) {
    return /התחל מחדש|איפוס|לקוח אחר|change customer|reset/i.test(normalizeHebrewText(text));
  }

  function bankDemoTurn(env) {
    const context = env.context || (typeof globalThis !== "undefined" && globalThis.context) || {};
    const input = env.input || (typeof globalThis !== "undefined" && globalThis.input) || {};
    const actions = env.actions || (typeof globalThis !== "undefined" && globalThis.actions) || null;
    const cognigyApi = env.api || (typeof api !== "undefined" ? api : ((typeof globalThis !== "undefined" && globalThis.api) || null));
    let state = initializeMockData(context);
    state.channelType = detectChannel(input);
    const utterance = getUserUtterance(input);
    state.lastUtterance = utterance;

    let messages;
    if (shouldReset(utterance)) {
      state = resetBankDemo(context);
      state.channelType = detectChannel(input);
      state.stage = "wait_customer_id";
      messages = ["איפסתי את השיחה. מה מספר תעודת הזהות שלך?"];
    } else if (state.stage === "locked") {
      messages = ["השיחה הזו נעולה אחרי ניסיונות אימות כושלים. כדי להתחיל מחדש כתוב 'התחל מחדש'."];
    } else if (!state.authenticated) {
      messages = authenticateOrAsk(context, utterance);
    } else {
      messages = handleAuthenticatedStage(context, utterance);
    }

    state.lastResponse = messages.join("\n");
    state.lastMessages = messages;
    if (actions && typeof actions.output === "function") {
      for (const message of messages) actions.output(message);
    } else if (actions && typeof actions.say === "function") {
      for (const message of messages) actions.say(message);
    } else if (cognigyApi && typeof cognigyApi.say === "function") {
      for (const message of messages) cognigyApi.say(message);
    }
    return messages;
  }

  const exported = {
    bankDemoTurn,
    initializeMockData,
    getUserUtterance,
    detectChannel,
    normalizeHebrewText,
    findCustomer,
    verifyPasskey,
    getCustomerAccounts,
    getProductsForAccount,
    detectIntent,
    detectProduct,
    extractAmount,
    extractDateFilter,
    extractTransactionFilters,
    searchTransactions,
    getStaticProductInfo,
    createDeepLink,
    formatMoney,
    formatTransactionList,
    validateTransfer,
    simulateTransfer,
    updatePhoneNumber,
    changeCreditLimit,
    changeSavingsContribution,
    _data: BANK_DEMO_DATA
  };

  if (typeof module !== "undefined" && module.exports) module.exports = exported;
  if (typeof input !== "undefined" && typeof context !== "undefined") {
    bankDemoTurn({
      input,
      context,
      actions: typeof actions !== "undefined" ? actions : null,
      api: typeof api !== "undefined" ? api : null
    });
  }
}());
