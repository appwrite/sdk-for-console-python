import json
import re
import requests_mock
import unittest
from urllib.parse import parse_qs, unquote, urlsplit

from appwrite_console.client import Client
from appwrite_console.input_file import InputFile
from appwrite_console.models import *
from appwrite_console.services.console import Console


class ConsoleServiceTest(unittest.TestCase):

    def setUp(self):
        self.client = Client()
        self.console = Console(self.client)

    @requests_mock.Mocker()
    def test_get_campaign(self, m):
        data = {
            "$id": "",
            "template": "",
            "title": "",
            "description": "",
        }
        headers = {'Content-Type': 'application/json'}
        m.request(
            'GET',
            requests_mock.ANY,
            text=json.dumps(data),
            headers=headers,
        )
        response = self.console.get_campaign(
            '<CAMPAIGN_ID>',
        )
        request = m.last_request
        url = urlsplit(request.url)
        self.assertEqual(
            unquote(url.path),
            '/v1/console/campaigns/<CAMPAIGN_ID>',
        )
        sent = parse_qs(url.query, keep_blank_values=True)
        self.assertEqual(sent, {})
        self.assertEqual(response.to_dict(), data)

    @requests_mock.Mocker()
    def test_get_coupon(self, m):
        data = {
            "$id": "NEWBONUS",
            "code": "NEWBONUS",
            "credits": 50,
            "expiration": "2020-10-15T06:38:00.000+00:00",
            "validity": 180.0,
            "campaign": "AppwriteHeroes",
            "status": "disabled",
            "onlyNewOrgs": True,
        }
        headers = {'Content-Type': 'application/json'}
        m.request(
            'GET',
            requests_mock.ANY,
            text=json.dumps(data),
            headers=headers,
        )
        response = self.console.get_coupon(
            '<COUPON_ID>',
        )
        request = m.last_request
        url = urlsplit(request.url)
        self.assertEqual(
            unquote(url.path),
            '/v1/console/coupons/<COUPON_ID>',
        )
        sent = parse_qs(url.query, keep_blank_values=True)
        self.assertEqual(sent, {})
        self.assertEqual(response.to_dict(), data)

    @requests_mock.Mocker()
    def test_list_databases(self, m):
        data = {
            "total": 5.0,
            "databases": [],
        }
        headers = {'Content-Type': 'application/json'}
        m.request(
            'GET',
            requests_mock.ANY,
            text=json.dumps(data),
            headers=headers,
        )
        response = self.console.list_databases(
            queries=[],
            search='<SEARCH>',
            total=False,
        )
        request = m.last_request
        url = urlsplit(request.url)
        self.assertEqual(
            unquote(url.path),
            '/v1/console/databases',
        )
        sent = parse_qs(url.query, keep_blank_values=True)
        self.assertEqual(
            sent,
            {
                'search': ['<SEARCH>'],
                'total': ['false'],
            },
        )
        self.assertEqual(response.to_dict(), data)

    @requests_mock.Mocker()
    def test_list_o_auth2_providers(self, m):
        data = {
            "total": 5.0,
            "oAuth2Providers": [],
        }
        headers = {'Content-Type': 'application/json'}
        m.request(
            'GET',
            requests_mock.ANY,
            text=json.dumps(data),
            headers=headers,
        )
        response = self.console.list_o_auth2_providers(
            total=False,
        )
        request = m.last_request
        url = urlsplit(request.url)
        self.assertEqual(
            unquote(url.path),
            '/v1/console/oauth2-providers',
        )
        sent = parse_qs(url.query, keep_blank_values=True)
        self.assertEqual(
            sent,
            {
                'total': ['false'],
            },
        )
        self.assertEqual(response.to_dict(), data)

    @requests_mock.Mocker()
    def test_get_plans(self, m):
        data = {
            "total": 5.0,
            "plans": [],
        }
        headers = {'Content-Type': 'application/json'}
        m.request(
            'GET',
            requests_mock.ANY,
            text=json.dumps(data),
            headers=headers,
        )
        response = self.console.get_plans(
            platform='appwrite',
        )
        request = m.last_request
        url = urlsplit(request.url)
        self.assertEqual(
            unquote(url.path),
            '/v1/console/plans',
        )
        sent = parse_qs(url.query, keep_blank_values=True)
        self.assertEqual(
            sent,
            {
                'platform': ['appwrite'],
            },
        )
        self.assertEqual(response.to_dict(), data)

    @requests_mock.Mocker()
    def test_get_plan(self, m):
        data = {
            "$id": "tier-0",
            "name": "Hobby",
            "desc": "Hobby plan",
            "order": 0.0,
            "price": 25,
            "trial": 14.0,
            "bandwidth": 25.0,
            "storage": 25.0,
            "imageTransformations": 100.0,
            "screenshotsGenerated": 50.0,
            "reviewCredits": 2000.0,
            "webhooks": 25.0,
            "wafRules": 2.0,
            "environments": 3.0,
            "projects": 2.0,
            "platforms": 3.0,
            "users": 25.0,
            "teams": 25.0,
            "databases": 25.0,
            "databasesReads": 500000.0,
            "databasesWrites": 250000.0,
            "databasesBatchSize": 100.0,
            "buckets": 25.0,
            "fileSize": 25.0,
            "functions": 25.0,
            "sites": 1.0,
            "executions": 25.0,
            "executionsRetentionCount": 10000.0,
            "GBHours": 100.0,
            "realtime": 25.0,
            "realtimeMessages": 100000.0,
            "messages": 1000.0,
            "topics": 1.0,
            "authPhone": 10.0,
            "domains": 5.0,
            "analyticsProperties": 5.0,
            "usageLogs": 30.0,
            "projectInactivityDays": 7.0,
            "alertLimit": 80.0,
            "monitors": 25.0,
            "probes": 1.0,
            "monitorsAllowProbes": True,
            "alertInterval": 60.0,
            "probeInterval": 60.0,
            "escalations": 10.0,
            "escalationSteps": 10.0,
            "alertRetention": 90.0,
            "addons": {},
            "budgetCapEnabled": True,
            "customSmtp": True,
            "emailBranding": True,
            "requiresPaymentMethod": True,
            "requiresBillingAddress": True,
            "isAvailable": True,
            "selfService": True,
            "premiumSupport": True,
            "budgeting": True,
            "supportsMockNumbers": True,
            "supportsOrganizationRoles": True,
            "supportsCredits": True,
            "supportsDedicatedDatabases": True,
            "supportsAI": True,
            "supportsDisposableEmailValidation": True,
            "supportsCanonicalEmailValidation": True,
            "supportsFreeEmailValidation": True,
            "supportsCorporateEmailValidation": True,
            "supportsProjectSpecificRoles": True,
            "usagePerProject": True,
            "supportedAddons": {
                "baa": True,
                "premiumGeoDB": True,
                "premiumGeoDBOrg": True,
                "sso": True,
                "ssoOrg": True,
                "ldap": True,
            },
            "deploymentSize": 30.0,
            "buildSize": 2000.0,
            "functionsIntervalMinimum": 60.0,
            "functionsAllowCron": True,
            "databasesAllowEncrypt": True,
            "group": "pro",
            "databaseComputeCredit": 10,
        }
        headers = {'Content-Type': 'application/json'}
        m.request(
            'GET',
            requests_mock.ANY,
            text=json.dumps(data),
            headers=headers,
        )
        response = self.console.get_plan(
            '<PLAN_ID>',
        )
        request = m.last_request
        url = urlsplit(request.url)
        self.assertEqual(
            unquote(url.path),
            '/v1/console/plans/<PLAN_ID>',
        )
        sent = parse_qs(url.query, keep_blank_values=True)
        self.assertEqual(sent, {})
        self.assertEqual(response.to_dict(), data)

    @requests_mock.Mocker()
    def test_list_postgres_extensions(self, m):
        data = {
            "total": 5.0,
            "extensions": [],
        }
        headers = {'Content-Type': 'application/json'}
        m.request(
            'GET',
            requests_mock.ANY,
            text=json.dumps(data),
            headers=headers,
        )
        response = self.console.list_postgres_extensions()
        request = m.last_request
        url = urlsplit(request.url)
        self.assertEqual(
            unquote(url.path),
            '/v1/console/postgres-extensions',
        )
        sent = parse_qs(url.query, keep_blank_values=True)
        self.assertEqual(sent, {})
        self.assertEqual(response.to_dict(), data)

    @requests_mock.Mocker()
    def test_get_program(self, m):
        data = {
            "$id": "",
            "title": "",
            "description": "",
            "tag": "",
            "icon": "",
            "url": "",
            "active": True,
            "external": True,
            "billingPlanId": "",
        }
        headers = {'Content-Type': 'application/json'}
        m.request(
            'GET',
            requests_mock.ANY,
            text=json.dumps(data),
            headers=headers,
        )
        response = self.console.get_program(
            '<PROGRAM_ID>',
        )
        request = m.last_request
        url = urlsplit(request.url)
        self.assertEqual(
            unquote(url.path),
            '/v1/console/programs/<PROGRAM_ID>',
        )
        sent = parse_qs(url.query, keep_blank_values=True)
        self.assertEqual(sent, {})
        self.assertEqual(response.to_dict(), data)

    @requests_mock.Mocker()
    def test_create_program_membership(self, m):
        data = {
            "$id": "5e5ea5c16897e",
            "$createdAt": "2020-10-15T06:38:00.000+00:00",
            "$updatedAt": "2020-10-15T06:38:00.000+00:00",
            "name": "VIP",
            "total": 7.0,
            "prefs": {},
            "budgetAlerts": [],
            "budgetNotify": [],
            "budgetCritical": [],
            "reviewCreditsOverage": True,
            "billingPlan": "tier-1",
            "billingPlanId": "tier-1",
            "billingPlanDetails": {
                "$id": "tier-0",
                "name": "Hobby",
                "desc": "Hobby plan",
                "order": 0.0,
                "price": 25,
                "trial": 14.0,
                "bandwidth": 25.0,
                "storage": 25.0,
                "imageTransformations": 100.0,
                "screenshotsGenerated": 50.0,
                "reviewCredits": 2000.0,
                "webhooks": 25.0,
                "wafRules": 2.0,
                "environments": 3.0,
                "projects": 2.0,
                "platforms": 3.0,
                "users": 25.0,
                "teams": 25.0,
                "databases": 25.0,
                "databasesReads": 500000.0,
                "databasesWrites": 250000.0,
                "databasesBatchSize": 100.0,
                "buckets": 25.0,
                "fileSize": 25.0,
                "functions": 25.0,
                "sites": 1.0,
                "executions": 25.0,
                "executionsRetentionCount": 10000.0,
                "GBHours": 100.0,
                "realtime": 25.0,
                "realtimeMessages": 100000.0,
                "messages": 1000.0,
                "topics": 1.0,
                "authPhone": 10.0,
                "domains": 5.0,
                "analyticsProperties": 5.0,
                "usageLogs": 30.0,
                "projectInactivityDays": 7.0,
                "alertLimit": 80.0,
                "monitors": 25.0,
                "probes": 1.0,
                "monitorsAllowProbes": True,
                "alertInterval": 60.0,
                "probeInterval": 60.0,
                "escalations": 10.0,
                "escalationSteps": 10.0,
                "alertRetention": 90.0,
                "addons": {},
                "budgetCapEnabled": True,
                "customSmtp": True,
                "emailBranding": True,
                "requiresPaymentMethod": True,
                "requiresBillingAddress": True,
                "isAvailable": True,
                "selfService": True,
                "premiumSupport": True,
                "budgeting": True,
                "supportsMockNumbers": True,
                "supportsOrganizationRoles": True,
                "supportsCredits": True,
                "supportsDedicatedDatabases": True,
                "supportsAI": True,
                "supportsDisposableEmailValidation": True,
                "supportsCanonicalEmailValidation": True,
                "supportsFreeEmailValidation": True,
                "supportsCorporateEmailValidation": True,
                "supportsProjectSpecificRoles": True,
                "usagePerProject": True,
                "supportedAddons": {
                    "baa": True,
                    "premiumGeoDB": True,
                    "premiumGeoDBOrg": True,
                    "sso": True,
                    "ssoOrg": True,
                    "ldap": True,
                },
                "deploymentSize": 30.0,
                "buildSize": 2000.0,
                "functionsIntervalMinimum": 60.0,
                "functionsAllowCron": True,
                "databasesAllowEncrypt": True,
                "group": "pro",
                "databaseComputeCredit": 10,
            },
            "billingEmail": "billing@org.example",
            "status": "active",
            "markedForDeletion": True,
            "ssoRequired": True,
            "platform": "imagine",
            "projects": [],
        }
        headers = {'Content-Type': 'application/json'}
        m.request(
            'POST',
            requests_mock.ANY,
            text=json.dumps(data),
            headers=headers,
        )
        response = self.console.create_program_membership(
            '<PROGRAM_ID>',
        )
        request = m.last_request
        url = urlsplit(request.url)
        self.assertEqual(
            unquote(url.path),
            '/v1/console/programs/<PROGRAM_ID>/memberships',
        )
        sent = json.loads(request.body or '{}')
        self.assertEqual(sent, {})
        self.assertEqual(response.to_dict(), data)

    @requests_mock.Mocker()
    def test_list_regions(self, m):
        data = {
            "total": 5.0,
            "regions": [],
        }
        headers = {'Content-Type': 'application/json'}
        m.request(
            'GET',
            requests_mock.ANY,
            text=json.dumps(data),
            headers=headers,
        )
        response = self.console.list_regions()
        request = m.last_request
        url = urlsplit(request.url)
        self.assertEqual(
            unquote(url.path),
            '/v1/console/regions',
        )
        sent = parse_qs(url.query, keep_blank_values=True)
        self.assertEqual(sent, {})
        self.assertEqual(response.to_dict(), data)

    @requests_mock.Mocker()
    def test_get_resource(self, m):
        data = ''
        headers = {'Content-Type': 'application/json'}
        m.request(
            'GET',
            requests_mock.ANY,
            text=json.dumps(data),
            headers=headers,
        )
        response = self.console.get_resource(
            '<VALUE>',
            'rules',
        )
        request = m.last_request
        url = urlsplit(request.url)
        self.assertEqual(
            unquote(url.path),
            '/v1/console/resources',
        )
        sent = parse_qs(url.query, keep_blank_values=True)
        self.assertEqual(
            sent,
            {
                'value': ['<VALUE>'],
                'type': ['rules'],
            },
        )
        self.assertEqual(response, data)

    @requests_mock.Mocker()
    def test_list_organization_scopes(self, m):
        data = {
            "total": 5.0,
            "scopes": [],
        }
        headers = {'Content-Type': 'application/json'}
        m.request(
            'GET',
            requests_mock.ANY,
            text=json.dumps(data),
            headers=headers,
        )
        response = self.console.list_organization_scopes(
            total=False,
        )
        request = m.last_request
        url = urlsplit(request.url)
        self.assertEqual(
            unquote(url.path),
            '/v1/console/scopes/organization',
        )
        sent = parse_qs(url.query, keep_blank_values=True)
        self.assertEqual(
            sent,
            {
                'total': ['false'],
            },
        )
        self.assertEqual(response.to_dict(), data)

    @requests_mock.Mocker()
    def test_list_project_scopes(self, m):
        data = {
            "total": 5.0,
            "scopes": [],
        }
        headers = {'Content-Type': 'application/json'}
        m.request(
            'GET',
            requests_mock.ANY,
            text=json.dumps(data),
            headers=headers,
        )
        response = self.console.list_project_scopes(
            total=False,
        )
        request = m.last_request
        url = urlsplit(request.url)
        self.assertEqual(
            unquote(url.path),
            '/v1/console/scopes/project',
        )
        sent = parse_qs(url.query, keep_blank_values=True)
        self.assertEqual(
            sent,
            {
                'total': ['false'],
            },
        )
        self.assertEqual(response.to_dict(), data)

    @requests_mock.Mocker()
    def test_create_source(self, m):
        data = ''
        headers = {'Content-Type': 'application/json'}
        m.request(
            'POST',
            requests_mock.ANY,
            text=json.dumps(data),
            headers=headers,
        )
        response = self.console.create_source(
            ref='<REF>',
            referrer='https://example.com',
            utm_source='<UTM_SOURCE>',
            utm_campaign='<UTM_CAMPAIGN>',
            utm_medium='<UTM_MEDIUM>',
        )
        request = m.last_request
        url = urlsplit(request.url)
        self.assertEqual(
            unquote(url.path),
            '/v1/console/sources',
        )
        sent = json.loads(request.body or '{}')
        self.assertEqual(
            sent,
            {
                'ref': '<REF>',
                'referrer': 'https://example.com',
                'utmSource': '<UTM_SOURCE>',
                'utmCampaign': '<UTM_CAMPAIGN>',
                'utmMedium': '<UTM_MEDIUM>',
            },
        )
        self.assertEqual(response, data)

    @requests_mock.Mocker()
    def test_update_sources(self, m):
        data = ''
        headers = {'Content-Type': 'application/json'}
        m.request(
            'PATCH',
            requests_mock.ANY,
            text=json.dumps(data),
            headers=headers,
        )
        response = self.console.update_sources(
            [],
        )
        request = m.last_request
        url = urlsplit(request.url)
        self.assertEqual(
            unquote(url.path),
            '/v1/console/sources',
        )
        sent = json.loads(request.body or '{}')
        self.assertEqual(
            sent,
            {
                'claims': [],
            },
        )
        self.assertEqual(response, data)

    @requests_mock.Mocker()
    def test_suggest_columns(self, m):
        data = {
            "total": 5.0,
            "columns": [],
        }
        headers = {'Content-Type': 'application/json'}
        m.request(
            'GET',
            requests_mock.ANY,
            text=json.dumps(data),
            headers=headers,
        )
        response = self.console.suggest_columns(
            '<DATABASE_ID>',
            '<TABLE_ID>',
            context='<CONTEXT>',
            min=1,
            max=1,
        )
        request = m.last_request
        url = urlsplit(request.url)
        self.assertEqual(
            unquote(url.path),
            '/v1/console/suggestions/columns',
        )
        sent = parse_qs(url.query, keep_blank_values=True)
        self.assertEqual(
            sent,
            {
                'databaseId': ['<DATABASE_ID>'],
                'tableId': ['<TABLE_ID>'],
                'context': ['<CONTEXT>'],
                'min': ['1'],
                'max': ['1'],
            },
        )
        self.assertEqual(response.to_dict(), data)

    @requests_mock.Mocker()
    def test_suggest_indexes(self, m):
        data = {
            "total": 5.0,
            "indexes": [],
        }
        headers = {'Content-Type': 'application/json'}
        m.request(
            'GET',
            requests_mock.ANY,
            text=json.dumps(data),
            headers=headers,
        )
        response = self.console.suggest_indexes(
            '<DATABASE_ID>',
            '<TABLE_ID>',
            min=1,
            max=1,
        )
        request = m.last_request
        url = urlsplit(request.url)
        self.assertEqual(
            unquote(url.path),
            '/v1/console/suggestions/indexes',
        )
        sent = parse_qs(url.query, keep_blank_values=True)
        self.assertEqual(
            sent,
            {
                'databaseId': ['<DATABASE_ID>'],
                'tableId': ['<TABLE_ID>'],
                'min': ['1'],
                'max': ['1'],
            },
        )
        self.assertEqual(response.to_dict(), data)

    @requests_mock.Mocker()
    def test_suggest_queries(self, m):
        data = ''
        headers = {'Content-Type': 'application/json'}
        m.request(
            'GET',
            requests_mock.ANY,
            text=json.dumps(data),
            headers=headers,
        )
        response = self.console.suggest_queries(
            'activities',
            '<INPUT>',
            database_id='<DATABASE_ID>',
            table_id='<TABLE_ID>',
        )
        request = m.last_request
        url = urlsplit(request.url)
        self.assertEqual(
            unquote(url.path),
            '/v1/console/suggestions/queries',
        )
        sent = parse_qs(url.query, keep_blank_values=True)
        self.assertEqual(
            sent,
            {
                'resource': ['activities'],
                'input': ['<INPUT>'],
                'databaseId': ['<DATABASE_ID>'],
                'tableId': ['<TABLE_ID>'],
            },
        )
        self.assertEqual(response, data)

    @requests_mock.Mocker()
    def test_get_email_template(self, m):
        data = {
            "templateId": "verification",
            "locale": "en_us",
            "message": "Click on the link to verify your account.",
            "senderName": "My User",
            "senderEmail": "mail@appwrite.io",
            "replyToEmail": "emails@appwrite.io",
            "replyToName": "Support Team",
            "subject": "Please verify your email address",
        }
        headers = {'Content-Type': 'application/json'}
        m.request(
            'GET',
            requests_mock.ANY,
            text=json.dumps(data),
            headers=headers,
        )
        response = self.console.get_email_template(
            'verification',
            locale='af',
        )
        request = m.last_request
        url = urlsplit(request.url)
        self.assertEqual(
            unquote(url.path),
            '/v1/console/templates/email/verification',
        )
        sent = parse_qs(url.query, keep_blank_values=True)
        self.assertEqual(
            sent,
            {
                'locale': ['af'],
            },
        )
        self.assertEqual(response.to_dict(), data)

    @requests_mock.Mocker()
    def test_variables(self, m):
        data = {
            "_APP_DOMAIN_TARGET_CNAME": "appwrite.io",
            "_APP_DOMAIN_TARGET_A": "127.0.0.1",
            "_APP_COMPUTE_BUILD_TIMEOUT": 900.0,
            "_APP_DOMAIN_TARGET_AAAA": "::1",
            "_APP_DOMAIN_TARGET_CAA": "digicert.com",
            "_APP_STORAGE_LIMIT": 30000000.0,
            "_APP_COMPUTE_SIZE_LIMIT": 30000000.0,
            "_APP_USAGE_STATS": "enabled",
            "_APP_VCS_ENABLED": True,
            "_APP_VCS_PROVIDERS": [],
            "_APP_VCS_PROVIDERS_WITH_REPOSITORY_CREATION": [],
            "_APP_VCS_PROVIDERS_WITH_PUBLIC_REPOSITORIES": [],
            "_APP_DOMAIN_ENABLED": True,
            "_APP_REVIEWS_ENABLED": True,
            "_APP_DOMAIN_SITES": "sites.localhost,sites.example.com",
            "_APP_DOMAIN_FUNCTIONS": "functions.localhost",
            "_APP_OPTIONS_FORCE_HTTPS": "enabled",
            "_APP_DOMAINS_NAMESERVERS": "ns1.example.com,ns2.example.com",
            "_APP_DB_ADAPTER": "mysql",
            "supportForAttributes": True,
            "supportForRelationships": True,
            "supportForOperators": True,
            "supportForSpatials": True,
            "supportForAggregations": True,
            "supportForJoins": True,
            "supportForSpatialIndexNull": True,
            "supportForFulltextWildcard": True,
            "supportForMultipleFulltextIndexes": True,
            "supportForTrigramIndex": True,
            "supportForAttributeResizing": True,
            "supportForSchemas": True,
            "maxIndexLength": 768.0,
            "supportForIntegerIds": True,
            "_APP_CONSOLE_EMAIL_VERIFICATION": "true",
            "_APP_DOMAIN_EMAIL": "appwrite.email",
            "_APP_DOMAIN_TARGET_SMTP": "mail.appwrite.email",
        }
        headers = {'Content-Type': 'application/json'}
        m.request(
            'GET',
            requests_mock.ANY,
            text=json.dumps(data),
            headers=headers,
        )
        response = self.console.variables()
        request = m.last_request
        url = urlsplit(request.url)
        self.assertEqual(
            unquote(url.path),
            '/v1/console/variables',
        )
        sent = parse_qs(url.query, keep_blank_values=True)
        self.assertEqual(sent, {})
        self.assertEqual(response.to_dict(), data)
