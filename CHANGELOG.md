# Change Log

## 0.22.0

* Breaking: Removed `projects.update_status` and `projects.update_console_access`. Appwrite accepts them only from a browser running the Console, so they could never succeed from this SDK
* Breaking: Removed the `pooler_cpu_request`, `pooler_cpu_limit`, `pooler_memory_request` and `pooler_memory_limit` parameters from `mysql.update_pooler` and `postgresql.update_pooler`
* Added: `sandboxes` service to create and manage sandboxes, their files, processes, ports and executions
* Added: `logs` service with `list` and `get`
* Added: SSO: `teams` methods for SSO providers and domains, `account.list_sso_providers`, `create_sso_token` and `create_sso_session`, and `create_sso_addon` on `organizations` and `projects`
* Added: `analytics` goals and annotations, and `goal_id` on `analytics.list_metrics`
* Added: `project.update_o_auth2_*` for Atlassian, Bird, Clerk, Instagram, Line, Linear, Netlify, Patreon, Railway, Reddit, Roblox, Strava, Supabase, Vercel, VK and WorkOS
* Added: Bird email and SMS providers in `messaging`, and `mutable_content` on `create_push` and `update_push`
* Added: `functions.list_frameworks`, and `framework`, `provider_comments`, `provider_deployments` and `provider_statuses` on `functions.create` and `update`; the three `provider_*` parameters on `sites.create` and `update`
* Added: `avatars.get_team_photo`, `update_team_photo` and `delete_team_photo`, and `user_id` on `update_photo` and `delete_photo`
* Added: `password`, `attempts` and `attempts_interval` on `waf.create_challenge_rule` and `update_challenge_rule`
* Added: `apps.get_usage`, `vcs.create_installation`, `shared` on `vcs.list_installations`, `projects.create_ldap_addon`, `organizations.update_review_credits`, `account.create_reward`, and `name` on `organization.update_project_transfer_status`

## 0.21.0

* Breaking: Replaced `userId` with `tokenId` on `createSession` and `updateRecoveryOTP`. Token creation returned the existing account's ID, revealing whether an email or phone was registered; tokens are now redeemed by their own `$id`
* Migrate: pass `token.$id` as `tokenId`; magic URL and OAuth2 redirects add a `tokenId` query parameter
* Note: the server still accepts `userId`, so older SDK versions keep working

## 0.20.0

* Removed: `ProjectKeyScopes.VIDEOS_PLAY`; video playback is covered by the `videos.read` scope
* Added: `renditions` to the `Video` model, listing the video's ready renditions
* Updated: `videos` method docs to describe guest playback under `videos.read`

## 0.19.0

* Added: `videos` service to create, list, get, update and delete videos from files in Storage
* Added: `videos.create_rendition`, `list_renditions`, `get_rendition` and `delete_rendition` to transcode a video into HLS, DASH or CMAF
* Added: `videos.create_caption`, `list_captions`, `update_caption` and `delete_caption` for subtitle tracks
* Added: `get_hls_manifest`, `get_dash_manifest`, `get_cmaf_hls_manifest`, `get_cmaf_dash_manifest`, `get_caption_manifest`, `get_thumbnail` and `get_timeline` playback URLs, and `list_codecs`
* Added: `project.list_video_profiles`, `create_video_profile`, `get_video_profile`, `update_video_profile` and `delete_video_profile`
* Added: `Video`, `VideoCodec`, `VideoProfile`, `VideoRendition` and `VideoCaption` models, their list models, and the `VideoCodecId`, `VideoOutput`, `VideoRenditionStatus`, `VideoCaptionStatus` and `VideoTimelineStatus` enums

## 0.18.0

* Breaking: `AlertSeverity` removed; `Alert.severity` is now a `MonitorSeverity`
* Breaking: `critical` removed from `Alert`; `metric` and `comparator` are `None` on an uptime alert
* Added: `monitors` service to create, list, get, update and delete HTTP, DNS, TCP, SMTP and usage monitors
* Added: `alerts` service to list and get alerts, and acknowledge them with `alerts.update`
* Added: `organization.list_escalations`, `create_escalation`, `get_escalation`, `update_escalation` and `delete_escalation`
* Added: `organizations.list_alerts`, `get_alert`, `list_monitors` and `get_monitor` for an organization's alerts and monitors
* Added: `Monitor`, `Escalation` and `EscalationStep` models, their list models, `AlertList`, the `Monitor*` enums, and `projectId`, `escalation*`, `latency` and `result` on `Alert`

## 0.17.0

* Added: `account.create_ldap_session` for LDAP sign-in
* Added: `project.update_ldap` and `project.create_ldap_test`, the `ProjectLDAPEncryption` enum and `ldap*` fields on `Project`
* Added: `sites.update_analytics` and `analyticsenabled` and `analyticspropertyid` on `Site`
* Added: `severity` on `Alert` and the `AlertSeverity` enum; `critical` is deprecated
* Added: `reason` on `DomainPrice`, set when a domain was not priced for the requested registration type
* Updated: requests send `X-Appwrite-Response-Format: 2.7.2`

## 0.16.0

* Breaking: `Review` model renamed to `CampaignReview`; `Campaign.reviews` is now `List[CampaignReview]`
* Added: response fields that hold secrets (API key and token secrets, password hashes, OAuth client secrets, MFA recovery codes, database passwords and connection strings, and more) carry `format: password` on the field, readable from `Model.model_fields[name].json_schema_extra` and `Model.model_json_schema()`, so callers can keep them out of logs and output
* Updated: requests send `X-Appwrite-Response-Format: 2.7.1`
* Added: `client.set_environment` to act in a project environment
* Added: project transfers: `organization.create_project_transfer`, `get_project_transfer`, `list_project_transfers`, `update_project_transfer_status` and `delete_project_transfer`, with the `Transfer` and `TransferList` models
* Added: account devices: `account.create_device`, `get_device`, `delete_device` and `update_device_session`, the `Device` model, `project.update_account_devices_policy`, `PolicyAccountDevices` and `ProjectPolicyId.ACCOUNT_DEVICES`
* Added: project preferences: `project.get_prefs` and `project.update_prefs`, `prefs` on `Project`, and `model_type` on project methods to type them; `AppwriteMigrationResource.PROJECT_PREFERENCES` and `project_preferences` on `MigrationReport`
* Added: `project.delete_passwords`
* Added: Naver and Vipps OAuth2 providers: `project.update_o_auth2_naver`, `update_o_auth2_vipps`, `update_o_auth2_vipps_sandbox`, the `OAuth2Naver` and `OAuth2Vipps` models, and the matching `OAuthProvider` and `ProjectOAuthProviderId` values
* Added: `proxy.update_function_rule`, `update_redirect_rule` and `update_site_rule`; `certificatestatus` and `expireat` on `ProxyRule`
* Added: `schedule` on WAF rules and their create and update methods
* Added: organization alerts: `organizations.update_alert`, the `Alert` model and the `AlertStatus`, `AlertMetric` and `AlertComparator` enums; `critical` and `notify` on `organizations.update_budget`
* Added: `MonitorType` and `MonitorResourceType` enums, and `alerts`, `monitors` and `reviews` read and write scopes on `ProjectKeyScopes`
* Added: analytics: `type` and `identify_users` on `analytics.create_property` and `update_property` (`type` and `identifyusers` on `AnalyticsProperty`), `interactive` on `analytics.create_event`, `prop_key` on `analytics.list_metrics`, `AnalyticsPropertyType`, `users` on `AnalyticsMetric` and `AnalyticsDimension.PROPS` and `USERID`
* Added: `items` on `Invoice` and the `InvoiceItem` model; `budgetcritical`, `budgetnotify` and `educationexpiresat` on `Organization`
* Added: `Environment` and `EnvironmentList` models, `environmentid` on `Project`, `username` on `Session`, `reason` on `ActivityEvent`, `membership` on `MigrationReport`, `scopes` on `TemplateSite` and `app_reviews_enabled` on `ConsoleVariables`
* Added: `ImageFormat.AUTO` and new `QuerySuggestionResource` values for devices, monitors, reviews and transfers

## 0.15.0

* Breaking: Python 3.9 is no longer supported; requires Python 3.10 or later
* Updated: requests send `X-Appwrite-Response-Format: 2.6.2`
* Updated: redirects are no longer followed; a 3xx raises `AppwriteException` naming the `Location`
* Fixed: path parameters of `.` or `..` raise `AppwriteException`
* Added: `project.update_deny_realtime_guests_policy`, the `PolicyDenyRealtimeGuests` model and `ProjectPolicyId.DENY_REALTIME_GUESTS`
* Added: `project.delete_sessions` to sign every user out of a project
* Added: `console.update_sources` to link pre-sign-up sources to the current user
* Added: `deploymentretention`, `deploymentretentionmax` and `deploymentsretentioncount` on `BillingPlan`
* Added: `app_domain_target_smtp` on `ConsoleVariables`
* Added: `AnalyticsDimension.BROWSERVERSION` and `OPERATINGSYSTEMVERSION`
* Added: `python-3.15`, `deno-2.9`, `go-1.27` and `rust-1.99` to `Runtime` and `BuildRuntime`
* Added: video and analytics annotation values to `QuerySuggestionResource`
* Fixed: path parameters and chunked-upload IDs are percent-encoded as one URL segment
* Updated: requires `requests>=2.34.2` and `urllib3>=2.8.0`
* Updated: docs for DNS record names, WAF conditions, scrypt limits and deployment retention

## 0.14.0

* Added: `strip_metadata` on `storage.create_bucket`, `update_bucket` and the `Bucket` model
* Fixed: `databases.list_documents` and `tables_db.list_rows` docs say SDK models fill the system fields that aggregate, groupBy and distinct results omit with empty values

## 0.13.0

* Breaking: requests send `X-Appwrite-Response-Format: 2.5.0`; responses follow the 2.5 shapes
* Breaking: removed `Topic.any()`, `Topic.all()` and `ResolvedTopic`; build topics with `Topic.path()`
* Breaking: `analytics.create_property` and `update_property` drop `public`, and `AnalyticsProperty.public` is removed
* Breaking: `tables_db`, `documents_db` and `vectors_db` `create` and `update` take `description` before `specification`
* Breaking: `messaging.create_email` takes `draft`, `html` and `scheduled_at` before `reply_to_email` and `reply_to_name`
* Breaking: `messaging.update_email`, `update_push` and `update_sms` take `topics`, `users` and `targets` before the content
* Breaking: `project.update_o_auth2_auth0`, `discord`, `git_hub`, `kakao`, `microsoft`, `okta`, `salesforce` and `zoho` take `enabled` before `prompt`; `apple` and `google` take `enabled` before `native_client_ids`
* Breaking: `organizations.list` takes `total` before `model_type`
* Added: `project` `list_environments`, `create_environment`, `get_environment`, `update_environment` and `delete_environment`
* Added: `project.update_password_rotation_policy`, the `PolicyPasswordRotation` model and `ProjectPolicyId.PASSWORD_ROTATION`
* Added: `mongo`, `mysql` and `postgresql` `promote_restoration`, and `restore_mode`, `target_name` and `auto_promote` on `create_restoration`
* Added: `proxy.create_smtp_rule`, the `ProxyRuleProtocol` enum and `ProxyRule.protocol`
* Added: `create_query` on `databases`, `documents_db` and `tables_db` to send list queries in the request body
* Added: optional `description` on create and update for databases, collections, tables, attributes, columns, indexes, buckets, functions, sites, variables, topics, webhooks and keys
* Added: `email_enabled` on `functions.update` and `Function`, and `ExecutionTrigger.EMAIL`
* Added: `total` on more list methods, such as `backups`, `domains`, `mongo`, `mysql`, `postgresql` and billing lists
* Added: `bundle_id` and `environment` on `account.create_push_target` and `update_push_target`
* Added: `fingerprints` on `project.create_android_platform`, `update_android_platform` and `PlatformAndroid`
* Added: `membership_id` on `teams.create_membership`, and `deny_list` on the password dictionary and personal data policies
* Added: `Query` aggregates, `group_by`, `having`, `distinct`, joins, `relationship`, `covers`, `spatial_equals`, `page` and `Query.builder()`
* Added: `trigram` index type, `Project.parent_id`, `ConsoleVariables` support flags and `BillingPlan.environments` and `functions_allow_cron`
* Updated: package classifiers list Python 3.13

## 0.12.0

* Added: `account` passkey methods `listPasskeys`, `createPasskey`, `getPasskey`, `updatePasskey`, `deletePasskey` and `updatePasskeyVerification`
* Added: `account.createPasskeyToken` and `account.updatePasskeyToken` for passkey sign-in
* Added: `users.listPasskeys`, `users.getPasskey`, `users.updatePasskey` and `users.deletePasskey`
* Added: `project.updatePasskeyPolicy` to configure passkey sign-in
* Added: `Passkey`, `PasskeyList`, `PasskeyChallenge` and `TokenSecret` models

## 0.11.0

* Added: optional `interval` parameter on `functions.create`, `functions.update` and `projects.create_schedule`
* Updated: `schedule` is optional on `projects.create_schedule`; pass either `schedule` or `interval`
* Added: `interval` on the `Function` and `Schedule` models, `functions_interval_minimum` on `BillingPlan`

## 0.10.0

* Breaking: `waf.get_rule` returns the model for the rule's `action` instead of `WafRule`, which is removed
* Breaking: `WafRuleList.rules` holds the action-specific rule models, so their fields are no longer dropped

## 0.9.0

* Breaking: `analytics.create_property` and `update_property` drop the `timezone` parameter
* Breaking: `AnalyticsProperty` drops `timezone` and `snippetid`, adds `accessedat` and `firstaccessedat`
* Breaking: `ConsoleVariables.app_assistant_enabled` removed
* Breaking: `oauth2` `resource` parameters take a list of resource URIs instead of a string
* Breaking: `waf` create and update rule methods take `conditions` as a list instead of a string
* Added: optional `state` parameter on `create_o_auth2_session` and `create_o_auth2_token`
* Added: `PolicyPasskey` model returned by `project.get_policy`, and `passkey` policy and auth method IDs
* Fixed: a file exactly one chunk in size uploads in a single request
* Updated: requests send `X-Appwrite-Response-Format` `2.4.0`

## 0.8.1

* Fixed: `Organization` accepts null `paymentMethodId`, billing dates, trial days and billing aggregation/invoice IDs
* Fixed: `PaymentMethod` accepts null card details, `mandateId`, `state` and `lastError`
* Fixed: `Invoice` accepts null `clientSecret` and `lastError`
* Fixed: `DedicatedDatabaseRestoration` accepts null `targetTime`, `startedAt`, `completedAt`, `sourceDatabaseId` and `backupId`
* Fixed: `DedicatedDatabase` accepts null `api`, `engine`, `connectionPort` and `credentialGeneration`, and `DedicatedDatabaseBranch` accepts null `port`
* Fixed: `BillingAddress` accepts null `addressLine2`, `state` and `postalCode`
* Fixed: `Estimation` and `EstimationUpdatePlan` accept null `discount`
* Fixed: `UsageBillingPlan` accepts null resource usage for plans that only define credits
* Updated: `analytics.create_event` docs: `engagement_time` accepts 0-4294967295

## 0.8.0

* Added: `Analytics` service with property CRUD, `create_event` and `list_metrics`
* Added: `AnalyticsDimension` and `AnalyticsInterval` enums and analytics property/metric models
* Added: `avatars.update_photo` and `avatars.delete_photo` for custom user photos
* Added: `Account` model, returned by `avatars.update_photo`
* Added: `avatarsStorageTotal` to `UsageOrganization`
* Added: Analytics values to `ProjectKeyScopes`, `QuerySuggestionResource`, `UsageEventMetric` and `UsageGaugeMetric`
* Added: Optional `total` parameter to list methods in `console`, `locale`, `functions`, `sites`, `vcs` and others
* Updated: `avatars.get_screenshot` docs: `headers` accepts only `Accept` and `Accept-Language`
* Fixed: Examples import enums from their defining modules, e.g. `appwrite_console.enums.analytics_interval`

## 0.7.1

* Fixed: Accepted nullable backup archive sizes and start timestamps.
* Fixed: Parsed restoration options as objects and accepted nullable start timestamps.
* Fixed: Accepted dedicated database deployment types in proxy rules.
* Fixed: Accepted unavailable billing usage and database connection statistics.

## 0.7.0

* Breaking: Removed `account.list_logs`, `teams.list_logs`, `users.list_logs` and the `Log`/`LogList` models
* Breaking: Removed dev keys: `projects.*_dev_key`, `client.set_dev_key`, `DevKey`, `DevKeyList`, `Project.devKeys`
* Breaking: Removed `project.get_usage`, `UsageProject`, `MetricBreakdown` and `ProjectUsageRange`
* Breaking: Removed `organizations.cancel_downgrade`
* Breaking: `tables_db.cutover_migration` renamed to `tables_db.create_cutover`
* Breaking: `update_credentials` on `mysql`, `postgresql` and `mongo` returns a `DedicatedDatabaseOperation`
* Breaking: `domains.get_zone` returns the zone file as `str`
* Breaking: Removed `DedicatedDatabaseSpecificationList.pricing` and `DedicatedDatabaseSpecificationPricing`; rates moved onto each specification
* Breaking: Removed `projectName`, `region`, `organizationName`, `organizationId`, `billingPlan` and `reason` from `Block`
* Breaking: `BillingPlanGroup.STARTER` replaced by `FREE` and `START`
* Breaking: `OrganizationKeyScopes` devKeys and `organization.keys` scopes replaced by `ORGANIZATION_PROJECTS_KEYS_READ/WRITE`
* Breaking: Removed `EmbeddingModel.EMBEDDING_GEMMA` and `EmbeddingModel.BGE_SMALL`
* Breaking: Removed `DEV_KEYS`, `EXECUTIONS` and `STATS` from `QuerySuggestionResource`
* Breaking: `UsageEventMetric` dedicated database metrics dropped the `{databaseInternalId}` segment
* Breaking: `messaging.update_email`, `update_push` and `update_sms` reordered optional parameters; pass them by keyword
* Breaking: New optional parameters shift positions in `update_o_auth2_*`, `create_email`, `create_document(s)`; pass them by keyword
* Added: `growth` service with `create_conversation` and `create_installation`, plus `GrowthConversation` and `ConversationType`
* Added: `Topic` helper in `appwrite_console.topic` for building MQTT push topics
* Added: `account.create_id_token_session` for Apple and Google ID tokens, with `IdTokenProvider`
* Added: OTP email verification and recovery methods on `account`
* Added: `duration` on `create_email_password_session` and `current` on `delete_sessions`
* Added: organization project key methods, such as `organization.create_project_key` and `create_ephemeral_project_key`
* Added: Cloudflare, Kakao, Resend, TikTok and Webflow OAuth2 providers, with models and `update_o_auth2_*` methods
* Added: `prompt` on Auth0, Discord, GitHub, Kakao, Microsoft, Okta, Salesforce and Zoho OAuth2, with prompt enums
* Added: `native_client_ids` and `native_enabled` on Apple and Google OAuth2
* Added: `password-pwned` policy, `update_password_pwned_policy`, `PolicyPasswordPwned` and `User.passwordPwned`
* Added: Appwrite messaging provider, `create_appwrite_provider` and `update_appwrite_provider`
* Added: `qos` and `expiry` on topics, `reply_to_email`/`reply_to_name` on emails, `channel_id` on push
* Added: `domains.list_prices`, `DomainPricesList`, and `renewalPrice`/`renewalPeriodYears` on `DomainPrice`
* Added: `transaction_id` on `create_document` and `create_documents` in `documents_db` and `vectors_db`
* Added: storage resize fields and `credentialGeneration` on `DedicatedDatabase`; per-spec rates on `DedicatedDatabaseSpecification`
* Added: `dart-3.13` and `flutter-3.47` runtimes, `jaspr` framework and `ImageGravity.AUTO`
* Added: DocumentsDB, VectorsDB, `avatars.write` and `dedicatedDatabases.execute` project key scopes
* Added: request and network usage dimensions, plus matching optional fields on `UsageDataPoint`
* Added: `Project.firstAccessedAt`, `Project.mcpAccessedAt`, `Identity.providerIdToken`, `Installation.organizationUrl`
* Added: `BillingPlan.usageAggregateOnlyMetrics`, `BillingPlan.eligibleCountries`, function and site storage on `AggregationTeam`
* Added: `otpVerification` and `otpRecovery` email templates
* Updated: `domains.get_price` is deprecated in favour of `domains.list_prices`
* Updated: `DomainPrice.price`, `FrameworkAdapter.fallbackFile`, `TemplateFramework.fallbackFile` and `TemplateSite.demoUrl` are optional
* Fixed: `get_attribute` and `get_column` parse bigint, varchar, text and spatial types
* Fixed: `update_relationship_column` calls the correct endpoint path
* Fixed: Multipart requests without a file are sent as `multipart/form-data`
* Fixed: Empty strings for required path parameters raise `AppwriteException`

## 0.6.0

* Breaking: `Execution.functionId` replaced by `resourceId` and `resourceType`
* Breaking: `UsageEventMetric` and `UsageGaugeMetric` are plain string constants, not `Enum` members
* Breaking: `list_events` and `list_gauges` take `metrics` as plain strings
* Breaking: `UsageOrganizationProject` usage fields are single totals, not `List[Metric]`
* Breaking: `conditions`, `resourceData`, `items`, `discounts`, `authorizationDetails` and `rows` are lists, not dicts
* Breaking: Removed `ProjectKeyScopes.DEDICATEDDATABASES_EXECUTE`
* Breaking: `Addon` enum renamed to `AddonKey`; `get_addon_price` takes `AddonKey`
* Added: `huggingface` OAuth2 provider, `OAuth2HuggingFace` and `update_o_auth2_hugging_face`
* Added: `avatars.get_photo` for Gravatar-backed profile photos
* Added: `scopes` on `sites.create`, `sites.update` and `Site`
* Added: `strategy` and `max_bucket_size` on WAF rate limit rules
* Added: `bun-1.4` runtime and build runtime
* Added: usage metrics for webhook events, phone auth, messages, per-service build mbSeconds and WAF challenges
* Added: `BillingPlan.databaseComputeCredit` and `BillingPlan.supportsDedicatedDatabases`
* Added: `Database.lifecycleState`, `Database.containerStatus` and `Database.error`
* Added: `DatabaseMigration.changelogWatermark`, `replicating` on replicas and members, `DedicatedDatabaseBranchList.total`
* Added: `_APP_VCS_PROVIDERS_WITH_PUBLIC_REPOSITORIES` and `_APP_VCS_PROVIDERS_WITH_REPOSITORY_CREATION`
* Fixed: chunked uploads only probe for prior progress when an `upload_id` is given
* Updated: `Project.wafEnabled` and `UsageDataPoint.time` are optional

## 0.5.0

* Breaking: `Preferences` serializes its keys at the top level, not nested under `data`
* Added: `target_database_id` on `create_restoration` for `mysql`, `postgresql`, and `mongo`
* Added: `DedicatedDatabaseRestoration.sourceDatabaseId`, the database a backup was restored from
* Fixed: `Document` and `Row` serialize nested `data` honouring `by_alias` and `exclude_*`
* Fixed: `AppwriteException` carries the raw `response` when parsing into a model fails
* Updated: `DedicatedDatabaseRestoration.databaseId` documents the database restored into
* Updated: relationship `type` and `on_delete` docstrings list their allowed values
* Updated: column type docstrings list `double` and the spatial types

## 0.4.0

* Breaking: Removed `standby_region` and `cross_region_replicas` from `mysql`, `postgresql`, and `mongo`
* Breaking: Removed `DedicatedDatabase.crossRegionReplicas` and `DedicatedDatabaseSpecificationPricing.crossRegionReplicaRate`
* Breaking: `PlanChangeLimits.projects` is now a `PlanChangeResourceCompliance`; per-project details moved to `projectCompliance`
* Breaking: Removed `PlanChangeLimits.totalProjects`, superseded by `projects.currentUsage`
* Added: `affiliates` service, with affiliate link, referral, and reward models
* Added: `proxy.create_invalidation` to purge CDN cache by tag, path, or domain
* Added: `tables_db.cutover_migration`, and `auto_cutover` on `create_migration`
* Added: `project.update_mfa_factors_policy` and the `mfa-factors` policy
* Added: `users.get_mfa_challenge`, returning the code for a custom MFA challenge
* Added: `custom` authentication factor on `AuthenticationFactor` and `MfaFactors`
* Added: `installation_scopes` on `project.update_o_auth_2_server`
* Added: `aggregate` on `usage.list_gauges`, for peak values over a window
* Added: `UsageEventMetric` and `UsageGaugeMetric` enums for `usage` metric names
* Added: `PlanChangeLimits.members` and `PlanChangeLimits.domains` compliance
* Updated: `usage.list_events` and `list_gauges` type `metrics` as enums
* Updated: `DatabaseMigration` reports `cutoverRequested`
* Updated: `syncStateConfirmed` is optional, and absent when no engine was probed

## 0.3.0

* Added: `UsageInterval`, `UsageEventDimension`, `UsageGaugeDimension`, `UsageOrderBy`, and `UsageOrderDirection` enums
* Updated: `list_events` and `list_gauges` accept those enums for `interval`, `dimensions`, `order_by`, and `order_dir`
* Fixed: `UsageProject` text embedding fields are lists of `Metric`, and their totals are numbers
* Fixed: `get_session`, `update_session`, and `delete_session` require `session_id` again

## 0.2.1

* Fixed: `Organization` accepts null for the billing, agreement, and startup program fields the server leaves unset
* Fixed: `BillingPlan` accepts plans that omit `usage.member`, `usage.realtimeBandwidth`, or `usage.credits`
* Fixed: `BillingPlan` accepts plans that omit the `seats` and `projects` addons, or an addon's `currency`

## 0.2.0

* Fixed: `list_regions` accepts a null `available`, which the server returns when access is unresolved
* Fixed: `Domain.transferStatus` accepts no status for a domain that is not being transferred
* Fixed: `Organization.billingBudget` accepts null when no budget is set
* Fixed: `BillingPlan` accepts plans that omit `members`, `activityLogs`, `backupsEnabled`, or `backupPolicies`
* Removed: `assistant` and `manager` services, which are internal to Cloud

## 0.1.0

* Added: First release of the Console Python SDK
