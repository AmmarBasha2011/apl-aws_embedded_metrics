# مكتبة aws_embedded_metrics للغة APL

مكتبة aws_embedded_metrics للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `aws_embedded_metrics`.

## التثبيت

```
عمار مكتبة تحميل aws_embedded_metrics
```

أو من داخل مشروعك:

```apl
استورد aws_embedded_metrics
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `aws_embedded_metrics`، فلازم تكون متسطبة:

```
pip install aws-embedded-metrics
```

## الكلمات اللي بتضيفها

**139 عنصراً عربياً** (الدوال: 108، الثوابت: 31).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اوس_يمبيديد_ميتريكس_إعداد_جلب_إعداد` | `aws_embedded_metrics.config.get_config` | دالة |
| `اوس_يمبيديد_ميتريكس_إعداد_كونفيجوراتيون_كونفيجوراتيون` | `aws_embedded_metrics.config.configuration.Configuration` | دالة |
| `اوس_يمبيديد_ميتريكس_إعداد_ينفيرونمينت_كونفيجوراتيون_بروفيدير_ينفيرونمينت_كونفيجوراتيون_بروفيدير` | `aws_embedded_metrics.config.environment_configuration_provider.EnvironmentConfigurationProvider` | دالة |
| `اوس_يمبيديد_ميتريكس_إعداد_ينفيرونمينت_كونفيجوراتيون_بروفيدير_ينفيرونمينت_كونفيجوراتيون_بروفيدير_جلب_كونفيجوراتيون` | `aws_embedded_metrics.config.environment_configuration_provider.EnvironmentConfigurationProvider.get_configuration` | دالة |
| `اوس_يمبيديد_ميتريكس_ستوراج_ريسولوتيون_ستوراج_ريسولوتيون` | `aws_embedded_metrics.storage_resolution.StorageResolution` | دالة |
| `اوس_يمبيديد_ميتريكس_ستوراج_ريسولوتيون_ستوراج_ريسولوتيون_ميتا` | `aws_embedded_metrics.storage_resolution.StorageResolutionMeta` | دالة |
| `اوس_يمبيديد_ميتريكس_سيرياليزيرس_سجل_سيرياليزير_سجل_سيرياليزير` | `aws_embedded_metrics.serializers.log_serializer.LogSerializer` | دالة |
| `اوس_يمبيديد_ميتريكس_سيرياليزيرس_سجل_سيرياليزير_سجل_سيرياليزير_سيرياليز` | `aws_embedded_metrics.serializers.log_serializer.LogSerializer.serialize` | دالة |
| `اوس_يمبيديد_ميتريكس_سيرياليزيرس_سيرياليزير` | `aws_embedded_metrics.serializers.Serializer` | دالة |
| `اوس_يمبيديد_ميتريكس_سيرياليزيرس_سيرياليزير_سيرياليز` | `aws_embedded_metrics.serializers.Serializer.serialize` | دالة |
| `اوس_يمبيديد_ميتريكس_سينكس_اجينت_سينك_اجينت_سينك` | `aws_embedded_metrics.sinks.agent_sink.AgentSink` | دالة |
| `اوس_يمبيديد_ميتريكس_سينكس_اجينت_سينك_اجينت_سينك_اسم` | `aws_embedded_metrics.sinks.agent_sink.AgentSink.name` | دالة |
| `اوس_يمبيديد_ميتريكس_سينكس_اجينت_سينك_اجينت_سينك_اكسيبت` | `aws_embedded_metrics.sinks.agent_sink.AgentSink.accept` | دالة |
| `اوس_يمبيديد_ميتريكس_سينكس_اجينت_سينك_جلب_سوكيت_كلينت` | `aws_embedded_metrics.sinks.agent_sink.get_socket_client` | دالة |
| `اوس_يمبيديد_ميتريكس_سينكس_اجينت_سينك_جلب_يندبوينت` | `aws_embedded_metrics.sinks.agent_sink.get_endpoint` | دالة |
| `اوس_يمبيديد_ميتريكس_سينكس_تكب_كلينت_تكب_كلينت` | `aws_embedded_metrics.sinks.tcp_client.TcpClient` | دالة |
| `اوس_يمبيديد_ميتريكس_سينكس_تكب_كلينت_تكب_كلينت_سيند_ميساج` | `aws_embedded_metrics.sinks.tcp_client.TcpClient.send_message` | دالة |
| `اوس_يمبيديد_ميتريكس_سينكس_تكب_كلينت_تكب_كلينت_كونيكت` | `aws_embedded_metrics.sinks.tcp_client.TcpClient.connect` | دالة |
| `اوس_يمبيديد_ميتريكس_سينكس_ستداوت_سينك_ستداوت_سينك` | `aws_embedded_metrics.sinks.stdout_sink.StdoutSink` | دالة |
| `اوس_يمبيديد_ميتريكس_سينكس_ستداوت_سينك_ستداوت_سينك_اسم` | `aws_embedded_metrics.sinks.stdout_sink.StdoutSink.name` | دالة |
| `اوس_يمبيديد_ميتريكس_سينكس_ستداوت_سينك_ستداوت_سينك_اكسيبت` | `aws_embedded_metrics.sinks.stdout_sink.StdoutSink.accept` | دالة |
| `اوس_يمبيديد_ميتريكس_سينكس_سوكيت_كلينت` | `aws_embedded_metrics.sinks.SocketClient` | دالة |
| `اوس_يمبيديد_ميتريكس_سينكس_سوكيت_كلينت_سيند_ميساج` | `aws_embedded_metrics.sinks.SocketClient.send_message` | دالة |
| `اوس_يمبيديد_ميتريكس_سينكس_سينك` | `aws_embedded_metrics.sinks.Sink` | دالة |
| `اوس_يمبيديد_ميتريكس_سينكس_سينك_اسم` | `aws_embedded_metrics.sinks.Sink.name` | دالة |
| `اوس_يمبيديد_ميتريكس_سينكس_سينك_اكسيبت` | `aws_embedded_metrics.sinks.Sink.accept` | دالة |
| `اوس_يمبيديد_ميتريكس_سينكس_ودب_كلينت_ودب_كلينت` | `aws_embedded_metrics.sinks.udp_client.UdpClient` | دالة |
| `اوس_يمبيديد_ميتريكس_سينكس_ودب_كلينت_ودب_كلينت_سيند_ميساج` | `aws_embedded_metrics.sinks.udp_client.UdpClient.send_message` | دالة |
| `اوس_يمبيديد_ميتريكس_فاليداتور_فاليدات_تيميستامب` | `aws_embedded_metrics.validator.validate_timestamp` | دالة |
| `اوس_يمبيديد_ميتريكس_فاليداتور_فاليدات_ديمينسيون_ضبط` | `aws_embedded_metrics.validator.validate_dimension_set` | دالة |
| `اوس_يمبيديد_ميتريكس_فاليداتور_فاليدات_متري` | `aws_embedded_metrics.validator.validate_metric` | دالة |
| `اوس_يمبيديد_ميتريكس_فاليداتور_فاليدات_ناميسباك` | `aws_embedded_metrics.validator.validate_namespace` | دالة |
| `اوس_يمبيديد_ميتريكس_لوجير_متري_متري` | `aws_embedded_metrics.logger.metric.Metric` | دالة |
| `اوس_يمبيديد_ميتريكس_لوجير_متري_متري_أضف_قيمة` | `aws_embedded_metrics.logger.metric.Metric.add_value` | دالة |
| `اوس_يمبيديد_ميتريكس_لوجير_ميتريكس_كونتيكست_ميتريكس_كونتيكست` | `aws_embedded_metrics.logger.metrics_context.MetricsContext` | دالة |
| `اوس_يمبيديد_ميتريكس_لوجير_ميتريكس_كونتيكست_ميتريكس_كونتيكست_إنشاء_انسخ_ويث_كونتيكست` | `aws_embedded_metrics.logger.metrics_context.MetricsContext.create_copy_with_context` | دالة |
| `اوس_يمبيديد_ميتريكس_لوجير_ميتريكس_كونتيكست_ميتريكس_كونتيكست_بوت_ديمينسيونس` | `aws_embedded_metrics.logger.metrics_context.MetricsContext.put_dimensions` | دالة |
| `اوس_يمبيديد_ميتريكس_لوجير_ميتريكس_كونتيكست_ميتريكس_كونتيكست_بوت_متري` | `aws_embedded_metrics.logger.metrics_context.MetricsContext.put_metric` | دالة |
| `اوس_يمبيديد_ميتريكس_لوجير_ميتريكس_كونتيكست_ميتريكس_كونتيكست_جلب_ديمينسيونس` | `aws_embedded_metrics.logger.metrics_context.MetricsContext.get_dimensions` | دالة |
| `اوس_يمبيديد_ميتريكس_لوجير_ميتريكس_كونتيكست_ميتريكس_كونتيكست_ريسيت_ديمينسيونس` | `aws_embedded_metrics.logger.metrics_context.MetricsContext.reset_dimensions` | دالة |
| `اوس_يمبيديد_ميتريكس_لوجير_ميتريكس_كونتيكست_ميتريكس_كونتيكست_ضبط_افتراضي_ديمينسيونس` | `aws_embedded_metrics.logger.metrics_context.MetricsContext.set_default_dimensions` | دالة |
| `اوس_يمبيديد_ميتريكس_لوجير_ميتريكس_كونتيكست_ميتريكس_كونتيكست_ضبط_بروبيرتي` | `aws_embedded_metrics.logger.metrics_context.MetricsContext.set_property` | دالة |
| `اوس_يمبيديد_ميتريكس_لوجير_ميتريكس_كونتيكست_ميتريكس_كونتيكست_ضبط_تيميستامب` | `aws_embedded_metrics.logger.metrics_context.MetricsContext.set_timestamp` | دالة |
| `اوس_يمبيديد_ميتريكس_لوجير_ميتريكس_كونتيكست_ميتريكس_كونتيكست_ضبط_ديمينسيونس` | `aws_embedded_metrics.logger.metrics_context.MetricsContext.set_dimensions` | دالة |
| `اوس_يمبيديد_ميتريكس_لوجير_ميتريكس_كونتيكست_ميتريكس_كونتيكست_يمبتي` | `aws_embedded_metrics.logger.metrics_context.MetricsContext.empty` | دالة |
| `اوس_يمبيديد_ميتريكس_لوجير_ميتريكس_لوجير_فاكتوري_إنشاء_ميتريكس_لوجير` | `aws_embedded_metrics.logger.metrics_logger_factory.create_metrics_logger` | دالة |
| `اوس_يمبيديد_ميتريكس_لوجير_ميتريكس_لوجير_ميتريكس_لوجير` | `aws_embedded_metrics.logger.metrics_logger.MetricsLogger` | دالة |
| `اوس_يمبيديد_ميتريكس_لوجير_ميتريكس_لوجير_ميتريكس_لوجير_أضف_ستاك_تراك` | `aws_embedded_metrics.logger.metrics_logger.MetricsLogger.add_stack_trace` | دالة |
| `اوس_يمبيديد_ميتريكس_لوجير_ميتريكس_لوجير_ميتريكس_لوجير_بوت_ديمينسيونس` | `aws_embedded_metrics.logger.metrics_logger.MetricsLogger.put_dimensions` | دالة |
| `اوس_يمبيديد_ميتريكس_لوجير_ميتريكس_لوجير_ميتريكس_لوجير_بوت_متري` | `aws_embedded_metrics.logger.metrics_logger.MetricsLogger.put_metric` | دالة |
| `اوس_يمبيديد_ميتريكس_لوجير_ميتريكس_لوجير_ميتريكس_لوجير_جديد` | `aws_embedded_metrics.logger.metrics_logger.MetricsLogger.new` | دالة |
| `اوس_يمبيديد_ميتريكس_لوجير_ميتريكس_لوجير_ميتريكس_لوجير_ريسيت_ديمينسيونس` | `aws_embedded_metrics.logger.metrics_logger.MetricsLogger.reset_dimensions` | دالة |
| `اوس_يمبيديد_ميتريكس_لوجير_ميتريكس_لوجير_ميتريكس_لوجير_ضبط_بروبيرتي` | `aws_embedded_metrics.logger.metrics_logger.MetricsLogger.set_property` | دالة |
| `اوس_يمبيديد_ميتريكس_لوجير_ميتريكس_لوجير_ميتريكس_لوجير_ضبط_تيميستامب` | `aws_embedded_metrics.logger.metrics_logger.MetricsLogger.set_timestamp` | دالة |
| `اوس_يمبيديد_ميتريكس_لوجير_ميتريكس_لوجير_ميتريكس_لوجير_ضبط_ديمينسيونس` | `aws_embedded_metrics.logger.metrics_logger.MetricsLogger.set_dimensions` | دالة |
| `اوس_يمبيديد_ميتريكس_لوجير_ميتريكس_لوجير_ميتريكس_لوجير_ضبط_ناميسباك` | `aws_embedded_metrics.logger.metrics_logger.MetricsLogger.set_namespace` | دالة |
| `اوس_يمبيديد_ميتريكس_لوجير_ميتريكس_لوجير_ميتريكس_لوجير_فلوش` | `aws_embedded_metrics.logger.metrics_logger.MetricsLogger.flush` | دالة |
| `اوس_يمبيديد_ميتريكس_لوجير_ميتريكس_لوجير_ميتريكس_لوجير_فلوش_تزامن` | `aws_embedded_metrics.logger.metrics_logger.MetricsLogger.flush_sync` | دالة |
| `اوس_يمبيديد_ميتريكس_وتيلس_كونفيرت_إلى_ميليسيكوندس` | `aws_embedded_metrics.utils.convert_to_milliseconds` | دالة |
| `اوس_يمبيديد_ميتريكس_وتيلس_نو` | `aws_embedded_metrics.utils.now` | دالة |
| `اوس_يمبيديد_ميتريكس_ونيت_ونيت` | `aws_embedded_metrics.unit.Unit` | دالة |
| `اوس_يمبيديد_ميتريكس_ونيت_ونيت_ميتا` | `aws_embedded_metrics.unit.UnitMeta` | دالة |
| `اوس_يمبيديد_ميتريكس_يكسيبتيونس_ديمينسيون_ضبط_يكسيديد_خطأ` | `aws_embedded_metrics.exceptions.DimensionSetExceededError` | دالة |
| `اوس_يمبيديد_ميتريكس_يكسيبتيونس_ينفاليد_تيميستامب_خطأ` | `aws_embedded_metrics.exceptions.InvalidTimestampError` | دالة |
| `اوس_يمبيديد_ميتريكس_يكسيبتيونس_ينفاليد_ديمينسيون_خطأ` | `aws_embedded_metrics.exceptions.InvalidDimensionError` | دالة |
| `اوس_يمبيديد_ميتريكس_يكسيبتيونس_ينفاليد_متري_خطأ` | `aws_embedded_metrics.exceptions.InvalidMetricError` | دالة |
| `اوس_يمبيديد_ميتريكس_يكسيبتيونس_ينفاليد_ناميسباك_خطأ` | `aws_embedded_metrics.exceptions.InvalidNamespaceError` | دالة |
| `اوس_يمبيديد_ميتريكس_ينفيرونمينت_افتراضي_ينفيرونمينت_افتراضي_ينفيرونمينت` | `aws_embedded_metrics.environment.default_environment.DefaultEnvironment` | دالة |
| `اوس_يمبيديد_ميتريكس_ينفيرونمينت_افتراضي_ينفيرونمينت_افتراضي_ينفيرونمينت_بروب` | `aws_embedded_metrics.environment.default_environment.DefaultEnvironment.probe` | دالة |
| `اوس_يمبيديد_ميتريكس_ينفيرونمينت_افتراضي_ينفيرونمينت_افتراضي_ينفيرونمينت_جلب_اسم` | `aws_embedded_metrics.environment.default_environment.DefaultEnvironment.get_name` | دالة |
| `اوس_يمبيديد_ميتريكس_ينفيرونمينت_افتراضي_ينفيرونمينت_افتراضي_ينفيرونمينت_جلب_سجل_جمّع_اسم` | `aws_embedded_metrics.environment.default_environment.DefaultEnvironment.get_log_group_name` | دالة |
| `اوس_يمبيديد_ميتريكس_ينفيرونمينت_افتراضي_ينفيرونمينت_افتراضي_ينفيرونمينت_جلب_سينك` | `aws_embedded_metrics.environment.default_environment.DefaultEnvironment.get_sink` | دالة |
| `اوس_يمبيديد_ميتريكس_ينفيرونمينت_افتراضي_ينفيرونمينت_افتراضي_ينفيرونمينت_جلب_نوع` | `aws_embedded_metrics.environment.default_environment.DefaultEnvironment.get_type` | دالة |
| `اوس_يمبيديد_ميتريكس_ينفيرونمينت_افتراضي_ينفيرونمينت_افتراضي_ينفيرونمينت_كونفيجور_كونتيكست` | `aws_embedded_metrics.environment.default_environment.DefaultEnvironment.configure_context` | دالة |
| `اوس_يمبيديد_ميتريكس_ينفيرونمينت_لامبدا_ينفيرونمينت_جلب_ينف` | `aws_embedded_metrics.environment.lambda_environment.get_env` | دالة |
| `اوس_يمبيديد_ميتريكس_ينفيرونمينت_لامبدا_ينفيرونمينت_لامبدا_ينفيرونمينت` | `aws_embedded_metrics.environment.lambda_environment.LambdaEnvironment` | دالة |
| `اوس_يمبيديد_ميتريكس_ينفيرونمينت_لامبدا_ينفيرونمينت_لامبدا_ينفيرونمينت_بروب` | `aws_embedded_metrics.environment.lambda_environment.LambdaEnvironment.probe` | دالة |
| `اوس_يمبيديد_ميتريكس_ينفيرونمينت_لامبدا_ينفيرونمينت_لامبدا_ينفيرونمينت_جلب_اسم` | `aws_embedded_metrics.environment.lambda_environment.LambdaEnvironment.get_name` | دالة |
| `اوس_يمبيديد_ميتريكس_ينفيرونمينت_لامبدا_ينفيرونمينت_لامبدا_ينفيرونمينت_جلب_سجل_جمّع_اسم` | `aws_embedded_metrics.environment.lambda_environment.LambdaEnvironment.get_log_group_name` | دالة |
| `اوس_يمبيديد_ميتريكس_ينفيرونمينت_لامبدا_ينفيرونمينت_لامبدا_ينفيرونمينت_جلب_سينك` | `aws_embedded_metrics.environment.lambda_environment.LambdaEnvironment.get_sink` | دالة |
| `اوس_يمبيديد_ميتريكس_ينفيرونمينت_لامبدا_ينفيرونمينت_لامبدا_ينفيرونمينت_جلب_نوع` | `aws_embedded_metrics.environment.lambda_environment.LambdaEnvironment.get_type` | دالة |
| `اوس_يمبيديد_ميتريكس_ينفيرونمينت_لامبدا_ينفيرونمينت_لامبدا_ينفيرونمينت_كونفيجور_كونتيكست` | `aws_embedded_metrics.environment.lambda_environment.LambdaEnvironment.configure_context` | دالة |
| `اوس_يمبيديد_ميتريكس_ينفيرونمينت_لوكال_ينفيرونمينت_لوكال_ينفيرونمينت` | `aws_embedded_metrics.environment.local_environment.LocalEnvironment` | دالة |
| `اوس_يمبيديد_ميتريكس_ينفيرونمينت_لوكال_ينفيرونمينت_لوكال_ينفيرونمينت_بروب` | `aws_embedded_metrics.environment.local_environment.LocalEnvironment.probe` | دالة |
| `اوس_يمبيديد_ميتريكس_ينفيرونمينت_لوكال_ينفيرونمينت_لوكال_ينفيرونمينت_جلب_اسم` | `aws_embedded_metrics.environment.local_environment.LocalEnvironment.get_name` | دالة |
| `اوس_يمبيديد_ميتريكس_ينفيرونمينت_لوكال_ينفيرونمينت_لوكال_ينفيرونمينت_جلب_سجل_جمّع_اسم` | `aws_embedded_metrics.environment.local_environment.LocalEnvironment.get_log_group_name` | دالة |
| `اوس_يمبيديد_ميتريكس_ينفيرونمينت_لوكال_ينفيرونمينت_لوكال_ينفيرونمينت_جلب_سينك` | `aws_embedded_metrics.environment.local_environment.LocalEnvironment.get_sink` | دالة |
| `اوس_يمبيديد_ميتريكس_ينفيرونمينت_لوكال_ينفيرونمينت_لوكال_ينفيرونمينت_جلب_نوع` | `aws_embedded_metrics.environment.local_environment.LocalEnvironment.get_type` | دالة |
| `اوس_يمبيديد_ميتريكس_ينفيرونمينت_لوكال_ينفيرونمينت_لوكال_ينفيرونمينت_كونفيجور_كونتيكست` | `aws_embedded_metrics.environment.local_environment.LocalEnvironment.configure_context` | دالة |
| `اوس_يمبيديد_ميتريكس_ينفيرونمينت_يك_2_ينفيرونمينت_EC_2_ينفيرونمينت` | `aws_embedded_metrics.environment.ec2_environment.EC2Environment` | دالة |
| `اوس_يمبيديد_ميتريكس_ينفيرونمينت_يك_2_ينفيرونمينت_EC_2_ينفيرونمينت_بروب` | `aws_embedded_metrics.environment.ec2_environment.EC2Environment.probe` | دالة |
| `اوس_يمبيديد_ميتريكس_ينفيرونمينت_يك_2_ينفيرونمينت_EC_2_ينفيرونمينت_جلب_اسم` | `aws_embedded_metrics.environment.ec2_environment.EC2Environment.get_name` | دالة |
| `اوس_يمبيديد_ميتريكس_ينفيرونمينت_يك_2_ينفيرونمينت_EC_2_ينفيرونمينت_جلب_سجل_جمّع_اسم` | `aws_embedded_metrics.environment.ec2_environment.EC2Environment.get_log_group_name` | دالة |
| `اوس_يمبيديد_ميتريكس_ينفيرونمينت_يك_2_ينفيرونمينت_EC_2_ينفيرونمينت_جلب_سينك` | `aws_embedded_metrics.environment.ec2_environment.EC2Environment.get_sink` | دالة |
| `اوس_يمبيديد_ميتريكس_ينفيرونمينت_يك_2_ينفيرونمينت_EC_2_ينفيرونمينت_جلب_نوع` | `aws_embedded_metrics.environment.ec2_environment.EC2Environment.get_type` | دالة |
| `اوس_يمبيديد_ميتريكس_ينفيرونمينت_يك_2_ينفيرونمينت_EC_2_ينفيرونمينت_كونفيجور_كونتيكست` | `aws_embedded_metrics.environment.ec2_environment.EC2Environment.configure_context` | دالة |
| `اوس_يمبيديد_ميتريكس_ينفيرونمينت_يك_2_ينفيرونمينت_فيتش_JSON` | `aws_embedded_metrics.environment.ec2_environment.fetchJSON` | دالة |
| `اوس_يمبيديد_ميتريكس_ينفيرونمينت_يك_2_ينفيرونمينت_فيتش_نص` | `aws_embedded_metrics.environment.ec2_environment.fetchString` | دالة |
| `اوس_يمبيديد_ميتريكس_ينفيرونمينت_ينفيرونمينت` | `aws_embedded_metrics.environment.Environment` | دالة |
| `اوس_يمبيديد_ميتريكس_ينفيرونمينت_ينفيرونمينت_بروب` | `aws_embedded_metrics.environment.Environment.probe` | دالة |
| `اوس_يمبيديد_ميتريكس_ينفيرونمينت_ينفيرونمينت_جلب_اسم` | `aws_embedded_metrics.environment.Environment.get_name` | دالة |
| `اوس_يمبيديد_ميتريكس_ينفيرونمينت_ينفيرونمينت_جلب_سجل_جمّع_اسم` | `aws_embedded_metrics.environment.Environment.get_log_group_name` | دالة |
| `اوس_يمبيديد_ميتريكس_ينفيرونمينت_ينفيرونمينت_جلب_سينك` | `aws_embedded_metrics.environment.Environment.get_sink` | دالة |
| `اوس_يمبيديد_ميتريكس_ينفيرونمينت_ينفيرونمينت_جلب_نوع` | `aws_embedded_metrics.environment.Environment.get_type` | دالة |
| `اوس_يمبيديد_ميتريكس_ينفيرونمينت_ينفيرونمينت_ديتيكتور_ريسولف_ينفيرونمينت` | `aws_embedded_metrics.environment.environment_detector.resolve_environment` | دالة |
| `اوس_يمبيديد_ميتريكس_ينفيرونمينت_ينفيرونمينت_ديتيكتور_ريسولف_ينفيرونمينت_تزامن` | `aws_embedded_metrics.environment.environment_detector.resolve_environment_sync` | دالة |
| `اوس_يمبيديد_ميتريكس_ينفيرونمينت_ينفيرونمينت_ديتيكتور_ينفيرونمينت_ذاكرة_مؤقتة` | `aws_embedded_metrics.environment.environment_detector.EnvironmentCache` | دالة |
| `اوس_يمبيديد_ميتريكس_ينفيرونمينت_ينفيرونمينت_كونفيجور_كونتيكست` | `aws_embedded_metrics.environment.Environment.configure_context` | دالة |
| `اوس_يمبيديد_ميتريكس_إعداد_ينفيرونمينت_كونفيجوراتيون_بروفيدير_AGENT_يندبوينت` | `aws_embedded_metrics.config.environment_configuration_provider.AGENT_ENDPOINT` | ثابت |
| `اوس_يمبيديد_ميتريكس_إعداد_ينفيرونمينت_كونفيجوراتيون_بروفيدير_EC2_ميتاداتا_يندبوينت` | `aws_embedded_metrics.config.environment_configuration_provider.EC2_METADATA_ENDPOINT` | ثابت |
| `اوس_يمبيديد_ميتريكس_إعداد_ينفيرونمينت_كونفيجوراتيون_بروفيدير_ENV_VAR_بريفيكس` | `aws_embedded_metrics.config.environment_configuration_provider.ENV_VAR_PREFIX` | ثابت |
| `اوس_يمبيديد_ميتريكس_إعداد_ينفيرونمينت_كونفيجوراتيون_بروفيدير_LOG_GROUP_NAME` | `aws_embedded_metrics.config.environment_configuration_provider.LOG_GROUP_NAME` | ثابت |
| `اوس_يمبيديد_ميتريكس_إعداد_ينفيرونمينت_كونفيجوراتيون_بروفيدير_LOG_تدفق_NAME` | `aws_embedded_metrics.config.environment_configuration_provider.LOG_STREAM_NAME` | ثابت |
| `اوس_يمبيديد_ميتريكس_إعداد_ينفيرونمينت_كونفيجوراتيون_بروفيدير_ديسابل_متري_يكستراكتيون` | `aws_embedded_metrics.config.environment_configuration_provider.DISABLE_METRIC_EXTRACTION` | ثابت |
| `اوس_يمبيديد_ميتريكس_إعداد_ينفيرونمينت_كونفيجوراتيون_بروفيدير_سيرفيك_NAME` | `aws_embedded_metrics.config.environment_configuration_provider.SERVICE_NAME` | ثابت |
| `اوس_يمبيديد_ميتريكس_إعداد_ينفيرونمينت_كونفيجوراتيون_بروفيدير_سيرفيك_TYPE` | `aws_embedded_metrics.config.environment_configuration_provider.SERVICE_TYPE` | ثابت |
| `اوس_يمبيديد_ميتريكس_إعداد_ينفيرونمينت_كونفيجوراتيون_بروفيدير_ناميسباك` | `aws_embedded_metrics.config.environment_configuration_provider.NAMESPACE` | ثابت |
| `اوس_يمبيديد_ميتريكس_إعداد_ينفيرونمينت_كونفيجوراتيون_بروفيدير_ينابل_DEBUG_تسجيل` | `aws_embedded_metrics.config.environment_configuration_provider.ENABLE_DEBUG_LOGGING` | ثابت |
| `اوس_يمبيديد_ميتريكس_إعداد_ينفيرونمينت_كونفيجوراتيون_بروفيدير_ينفيرونمينت_وفيريد` | `aws_embedded_metrics.config.environment_configuration_provider.ENVIRONMENT_OVERRIDE` | ثابت |
| `اوس_يمبيديد_ميتريكس_سيرياليزيرس_سجل_سيرياليزير_MAX_داتابوينتس_PER_متري` | `aws_embedded_metrics.serializers.log_serializer.MAX_DATAPOINTS_PER_METRIC` | ثابت |
| `اوس_يمبيديد_ميتريكس_سيرياليزيرس_سجل_سيرياليزير_MAX_ديمينسيون_SET_SIZE` | `aws_embedded_metrics.serializers.log_serializer.MAX_DIMENSION_SET_SIZE` | ثابت |
| `اوس_يمبيديد_ميتريكس_سيرياليزيرس_سجل_سيرياليزير_MAX_ميتريكس_PER_EVENT` | `aws_embedded_metrics.serializers.log_serializer.MAX_METRICS_PER_EVENT` | ثابت |
| `اوس_يمبيديد_ميتريكس_كونستانتس_MAX_تيميستامب_PAST_AGE` | `aws_embedded_metrics.constants.MAX_TIMESTAMP_PAST_AGE` | ثابت |
| `اوس_يمبيديد_ميتريكس_كونستانتس_MAX_تيميستامب_فوتور_AGE` | `aws_embedded_metrics.constants.MAX_TIMESTAMP_FUTURE_AGE` | ثابت |
| `اوس_يمبيديد_ميتريكس_كونستانتس_MAX_داتابوينتس_PER_متري` | `aws_embedded_metrics.constants.MAX_DATAPOINTS_PER_METRIC` | ثابت |
| `اوس_يمبيديد_ميتريكس_كونستانتس_MAX_ديمينسيون_NAME_طول` | `aws_embedded_metrics.constants.MAX_DIMENSION_NAME_LENGTH` | ثابت |
| `اوس_يمبيديد_ميتريكس_كونستانتس_MAX_ديمينسيون_SET_SIZE` | `aws_embedded_metrics.constants.MAX_DIMENSION_SET_SIZE` | ثابت |
| `اوس_يمبيديد_ميتريكس_كونستانتس_MAX_ديمينسيون_VALUE_طول` | `aws_embedded_metrics.constants.MAX_DIMENSION_VALUE_LENGTH` | ثابت |
| `اوس_يمبيديد_ميتريكس_كونستانتس_MAX_متري_NAME_طول` | `aws_embedded_metrics.constants.MAX_METRIC_NAME_LENGTH` | ثابت |
| `اوس_يمبيديد_ميتريكس_كونستانتس_MAX_ميتريكس_PER_EVENT` | `aws_embedded_metrics.constants.MAX_METRICS_PER_EVENT` | ثابت |
| `اوس_يمبيديد_ميتريكس_كونستانتس_MAX_ناميسباك_طول` | `aws_embedded_metrics.constants.MAX_NAMESPACE_LENGTH` | ثابت |
| `اوس_يمبيديد_ميتريكس_كونستانتس_VALID_ناميسباك_REGEX` | `aws_embedded_metrics.constants.VALID_NAMESPACE_REGEX` | ثابت |
| `اوس_يمبيديد_ميتريكس_كونستانتس_افتراضي_ناميسباك` | `aws_embedded_metrics.constants.DEFAULT_NAMESPACE` | ثابت |
| `اوس_يمبيديد_ميتريكس_كونستانتس_تيميستامب` | `aws_embedded_metrics.constants.TIMESTAMP` | ثابت |
| `اوس_يمبيديد_ميتريكس_ينفيرونمينت_يك_2_ينفيرونمينت_TOKEN_ريكويست_هيدير_KEY` | `aws_embedded_metrics.environment.ec2_environment.TOKEN_REQUEST_HEADER_KEY` | ثابت |
| `اوس_يمبيديد_ميتريكس_ينفيرونمينت_يك_2_ينفيرونمينت_TOKEN_ريكويست_هيدير_VALUE` | `aws_embedded_metrics.environment.ec2_environment.TOKEN_REQUEST_HEADER_VALUE` | ثابت |
| `اوس_يمبيديد_ميتريكس_ينفيرونمينت_يك_2_ينفيرونمينت_TOKEN_يندبوينت` | `aws_embedded_metrics.environment.ec2_environment.TOKEN_ENDPOINT` | ثابت |
| `اوس_يمبيديد_ميتريكس_ينفيرونمينت_يك_2_ينفيرونمينت_افتراضي_EC2_ميتاداتا_يندبوينت` | `aws_embedded_metrics.environment.ec2_environment.DEFAULT_EC2_METADATA_ENDPOINT` | ثابت |
| `اوس_يمبيديد_ميتريكس_ينفيرونمينت_يك_2_ينفيرونمينت_ميتاداتا_ريكويست_هيدير_KEY` | `aws_embedded_metrics.environment.ec2_environment.METADATA_REQUEST_HEADER_KEY` | ثابت |
