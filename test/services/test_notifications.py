import json
import re
import requests_mock
import unittest
from urllib.parse import parse_qs, unquote, urlsplit

from appwrite_console.client import Client
from appwrite_console.input_file import InputFile
from appwrite_console.models import *
from appwrite_console.services.notifications import Notifications


class NotificationsServiceTest(unittest.TestCase):

    def setUp(self):
        self.client = Client()
        self.notifications = Notifications(self.client)

    @requests_mock.Mocker()
    def test_list(self, m):
        data = {
            "total": 5.0,
            "notifications": [],
        }
        headers = {'Content-Type': 'application/json'}
        m.request(
            'GET',
            requests_mock.ANY,
            text=json.dumps(data),
            headers=headers,
        )
        response = self.notifications.list(
            queries=[],
            total=False,
        )
        request = m.last_request
        url = urlsplit(request.url)
        self.assertEqual(
            unquote(url.path),
            '/v1/notifications',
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
    def test_update(self, m):
        data = {
            "$id": "5e5ea5c16897e",
            "$createdAt": "2020-10-15T06:38:00.000+00:00",
            "$updatedAt": "2020-10-15T06:38:00.000+00:00",
            "type": "info",
            "channel": "email",
            "resourceType": "users",
            "resourceId": "5e5bb8c16897e",
            "parentResourceType": "projects",
            "parentResourceId": "5e5bb8c16897e",
            "teamId": "5e5bb8c16897e",
            "subjectType": "alerts",
            "subjectId": "5e5bb8c16897e",
            "status": "firing",
            "title": "New sign-in detected",
            "body": "A new device signed in to your account.",
        }
        headers = {'Content-Type': 'application/json'}
        m.request(
            'PATCH',
            requests_mock.ANY,
            text=json.dumps(data),
            headers=headers,
        )
        response = self.notifications.update(
            '<NOTIFICATION_ID>',
            False,
        )
        request = m.last_request
        url = urlsplit(request.url)
        self.assertEqual(
            unquote(url.path),
            '/v1/notifications/<NOTIFICATION_ID>',
        )
        sent = json.loads(request.body or '{}')
        self.assertEqual(
            sent,
            {
                'read': False,
            },
        )
        self.assertEqual(response.to_dict(), data)
