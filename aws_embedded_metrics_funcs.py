"""مولّد تلقائياً — مكتبة aws_embedded_metrics لـ APL.

مكتبة aws_embedded_metrics للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aws_embedded_metrics، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AWS_EMBEDDED_METRICS_FUNCS = {
    "اوس_يمبيديد_ميتريكس_إعداد_جلب_إعداد": "aws_embedded_metrics.config.get_config",
    "اوس_يمبيديد_ميتريكس_إعداد_كونفيجوراتيون_كونفيجوراتيون": "aws_embedded_metrics.config.configuration.Configuration",
    "اوس_يمبيديد_ميتريكس_إعداد_ينفيرونمينت_كونفيجوراتيون_بروفيدير_ينفيرونمينت_كونفيجوراتيون_بروفيدير": "aws_embedded_metrics.config.environment_configuration_provider.EnvironmentConfigurationProvider",
    "اوس_يمبيديد_ميتريكس_إعداد_ينفيرونمينت_كونفيجوراتيون_بروفيدير_ينفيرونمينت_كونفيجوراتيون_بروفيدير_جلب_كونفيجوراتيون": "aws_embedded_metrics.config.environment_configuration_provider.EnvironmentConfigurationProvider.get_configuration",
    "اوس_يمبيديد_ميتريكس_ستوراج_ريسولوتيون_ستوراج_ريسولوتيون": "aws_embedded_metrics.storage_resolution.StorageResolution",
    "اوس_يمبيديد_ميتريكس_ستوراج_ريسولوتيون_ستوراج_ريسولوتيون_ميتا": "aws_embedded_metrics.storage_resolution.StorageResolutionMeta",
    "اوس_يمبيديد_ميتريكس_سيرياليزيرس_سجل_سيرياليزير_سجل_سيرياليزير": "aws_embedded_metrics.serializers.log_serializer.LogSerializer",
    "اوس_يمبيديد_ميتريكس_سيرياليزيرس_سجل_سيرياليزير_سجل_سيرياليزير_سيرياليز": "aws_embedded_metrics.serializers.log_serializer.LogSerializer.serialize",
    "اوس_يمبيديد_ميتريكس_سيرياليزيرس_سيرياليزير": "aws_embedded_metrics.serializers.Serializer",
    "اوس_يمبيديد_ميتريكس_سيرياليزيرس_سيرياليزير_سيرياليز": "aws_embedded_metrics.serializers.Serializer.serialize",
    "اوس_يمبيديد_ميتريكس_سينكس_اجينت_سينك_اجينت_سينك": "aws_embedded_metrics.sinks.agent_sink.AgentSink",
    "اوس_يمبيديد_ميتريكس_سينكس_اجينت_سينك_اجينت_سينك_اسم": "aws_embedded_metrics.sinks.agent_sink.AgentSink.name",
    "اوس_يمبيديد_ميتريكس_سينكس_اجينت_سينك_اجينت_سينك_اكسيبت": "aws_embedded_metrics.sinks.agent_sink.AgentSink.accept",
    "اوس_يمبيديد_ميتريكس_سينكس_اجينت_سينك_جلب_سوكيت_كلينت": "aws_embedded_metrics.sinks.agent_sink.get_socket_client",
    "اوس_يمبيديد_ميتريكس_سينكس_اجينت_سينك_جلب_يندبوينت": "aws_embedded_metrics.sinks.agent_sink.get_endpoint",
    "اوس_يمبيديد_ميتريكس_سينكس_تكب_كلينت_تكب_كلينت": "aws_embedded_metrics.sinks.tcp_client.TcpClient",
    "اوس_يمبيديد_ميتريكس_سينكس_تكب_كلينت_تكب_كلينت_سيند_ميساج": "aws_embedded_metrics.sinks.tcp_client.TcpClient.send_message",
    "اوس_يمبيديد_ميتريكس_سينكس_تكب_كلينت_تكب_كلينت_كونيكت": "aws_embedded_metrics.sinks.tcp_client.TcpClient.connect",
    "اوس_يمبيديد_ميتريكس_سينكس_ستداوت_سينك_ستداوت_سينك": "aws_embedded_metrics.sinks.stdout_sink.StdoutSink",
    "اوس_يمبيديد_ميتريكس_سينكس_ستداوت_سينك_ستداوت_سينك_اسم": "aws_embedded_metrics.sinks.stdout_sink.StdoutSink.name",
    "اوس_يمبيديد_ميتريكس_سينكس_ستداوت_سينك_ستداوت_سينك_اكسيبت": "aws_embedded_metrics.sinks.stdout_sink.StdoutSink.accept",
    "اوس_يمبيديد_ميتريكس_سينكس_سوكيت_كلينت": "aws_embedded_metrics.sinks.SocketClient",
    "اوس_يمبيديد_ميتريكس_سينكس_سوكيت_كلينت_سيند_ميساج": "aws_embedded_metrics.sinks.SocketClient.send_message",
    "اوس_يمبيديد_ميتريكس_سينكس_سينك": "aws_embedded_metrics.sinks.Sink",
    "اوس_يمبيديد_ميتريكس_سينكس_سينك_اسم": "aws_embedded_metrics.sinks.Sink.name",
    "اوس_يمبيديد_ميتريكس_سينكس_سينك_اكسيبت": "aws_embedded_metrics.sinks.Sink.accept",
    "اوس_يمبيديد_ميتريكس_سينكس_ودب_كلينت_ودب_كلينت": "aws_embedded_metrics.sinks.udp_client.UdpClient",
    "اوس_يمبيديد_ميتريكس_سينكس_ودب_كلينت_ودب_كلينت_سيند_ميساج": "aws_embedded_metrics.sinks.udp_client.UdpClient.send_message",
    "اوس_يمبيديد_ميتريكس_فاليداتور_فاليدات_تيميستامب": "aws_embedded_metrics.validator.validate_timestamp",
    "اوس_يمبيديد_ميتريكس_فاليداتور_فاليدات_ديمينسيون_ضبط": "aws_embedded_metrics.validator.validate_dimension_set",
    "اوس_يمبيديد_ميتريكس_فاليداتور_فاليدات_متري": "aws_embedded_metrics.validator.validate_metric",
    "اوس_يمبيديد_ميتريكس_فاليداتور_فاليدات_ناميسباك": "aws_embedded_metrics.validator.validate_namespace",
    "اوس_يمبيديد_ميتريكس_لوجير_متري_متري": "aws_embedded_metrics.logger.metric.Metric",
    "اوس_يمبيديد_ميتريكس_لوجير_متري_متري_أضف_قيمة": "aws_embedded_metrics.logger.metric.Metric.add_value",
    "اوس_يمبيديد_ميتريكس_لوجير_ميتريكس_كونتيكست_ميتريكس_كونتيكست": "aws_embedded_metrics.logger.metrics_context.MetricsContext",
    "اوس_يمبيديد_ميتريكس_لوجير_ميتريكس_كونتيكست_ميتريكس_كونتيكست_إنشاء_انسخ_ويث_كونتيكست": "aws_embedded_metrics.logger.metrics_context.MetricsContext.create_copy_with_context",
    "اوس_يمبيديد_ميتريكس_لوجير_ميتريكس_كونتيكست_ميتريكس_كونتيكست_بوت_ديمينسيونس": "aws_embedded_metrics.logger.metrics_context.MetricsContext.put_dimensions",
    "اوس_يمبيديد_ميتريكس_لوجير_ميتريكس_كونتيكست_ميتريكس_كونتيكست_بوت_متري": "aws_embedded_metrics.logger.metrics_context.MetricsContext.put_metric",
    "اوس_يمبيديد_ميتريكس_لوجير_ميتريكس_كونتيكست_ميتريكس_كونتيكست_جلب_ديمينسيونس": "aws_embedded_metrics.logger.metrics_context.MetricsContext.get_dimensions",
    "اوس_يمبيديد_ميتريكس_لوجير_ميتريكس_كونتيكست_ميتريكس_كونتيكست_ريسيت_ديمينسيونس": "aws_embedded_metrics.logger.metrics_context.MetricsContext.reset_dimensions",
    "اوس_يمبيديد_ميتريكس_لوجير_ميتريكس_كونتيكست_ميتريكس_كونتيكست_ضبط_افتراضي_ديمينسيونس": "aws_embedded_metrics.logger.metrics_context.MetricsContext.set_default_dimensions",
    "اوس_يمبيديد_ميتريكس_لوجير_ميتريكس_كونتيكست_ميتريكس_كونتيكست_ضبط_بروبيرتي": "aws_embedded_metrics.logger.metrics_context.MetricsContext.set_property",
    "اوس_يمبيديد_ميتريكس_لوجير_ميتريكس_كونتيكست_ميتريكس_كونتيكست_ضبط_تيميستامب": "aws_embedded_metrics.logger.metrics_context.MetricsContext.set_timestamp",
    "اوس_يمبيديد_ميتريكس_لوجير_ميتريكس_كونتيكست_ميتريكس_كونتيكست_ضبط_ديمينسيونس": "aws_embedded_metrics.logger.metrics_context.MetricsContext.set_dimensions",
    "اوس_يمبيديد_ميتريكس_لوجير_ميتريكس_كونتيكست_ميتريكس_كونتيكست_يمبتي": "aws_embedded_metrics.logger.metrics_context.MetricsContext.empty",
    "اوس_يمبيديد_ميتريكس_لوجير_ميتريكس_لوجير_فاكتوري_إنشاء_ميتريكس_لوجير": "aws_embedded_metrics.logger.metrics_logger_factory.create_metrics_logger",
    "اوس_يمبيديد_ميتريكس_لوجير_ميتريكس_لوجير_ميتريكس_لوجير": "aws_embedded_metrics.logger.metrics_logger.MetricsLogger",
    "اوس_يمبيديد_ميتريكس_لوجير_ميتريكس_لوجير_ميتريكس_لوجير_أضف_ستاك_تراك": "aws_embedded_metrics.logger.metrics_logger.MetricsLogger.add_stack_trace",
    "اوس_يمبيديد_ميتريكس_لوجير_ميتريكس_لوجير_ميتريكس_لوجير_بوت_ديمينسيونس": "aws_embedded_metrics.logger.metrics_logger.MetricsLogger.put_dimensions",
    "اوس_يمبيديد_ميتريكس_لوجير_ميتريكس_لوجير_ميتريكس_لوجير_بوت_متري": "aws_embedded_metrics.logger.metrics_logger.MetricsLogger.put_metric",
    "اوس_يمبيديد_ميتريكس_لوجير_ميتريكس_لوجير_ميتريكس_لوجير_جديد": "aws_embedded_metrics.logger.metrics_logger.MetricsLogger.new",
    "اوس_يمبيديد_ميتريكس_لوجير_ميتريكس_لوجير_ميتريكس_لوجير_ريسيت_ديمينسيونس": "aws_embedded_metrics.logger.metrics_logger.MetricsLogger.reset_dimensions",
    "اوس_يمبيديد_ميتريكس_لوجير_ميتريكس_لوجير_ميتريكس_لوجير_ضبط_بروبيرتي": "aws_embedded_metrics.logger.metrics_logger.MetricsLogger.set_property",
    "اوس_يمبيديد_ميتريكس_لوجير_ميتريكس_لوجير_ميتريكس_لوجير_ضبط_تيميستامب": "aws_embedded_metrics.logger.metrics_logger.MetricsLogger.set_timestamp",
    "اوس_يمبيديد_ميتريكس_لوجير_ميتريكس_لوجير_ميتريكس_لوجير_ضبط_ديمينسيونس": "aws_embedded_metrics.logger.metrics_logger.MetricsLogger.set_dimensions",
    "اوس_يمبيديد_ميتريكس_لوجير_ميتريكس_لوجير_ميتريكس_لوجير_ضبط_ناميسباك": "aws_embedded_metrics.logger.metrics_logger.MetricsLogger.set_namespace",
    "اوس_يمبيديد_ميتريكس_لوجير_ميتريكس_لوجير_ميتريكس_لوجير_فلوش": "aws_embedded_metrics.logger.metrics_logger.MetricsLogger.flush",
    "اوس_يمبيديد_ميتريكس_لوجير_ميتريكس_لوجير_ميتريكس_لوجير_فلوش_تزامن": "aws_embedded_metrics.logger.metrics_logger.MetricsLogger.flush_sync",
    "اوس_يمبيديد_ميتريكس_وتيلس_كونفيرت_إلى_ميليسيكوندس": "aws_embedded_metrics.utils.convert_to_milliseconds",
    "اوس_يمبيديد_ميتريكس_وتيلس_نو": "aws_embedded_metrics.utils.now",
    "اوس_يمبيديد_ميتريكس_ونيت_ونيت": "aws_embedded_metrics.unit.Unit",
    "اوس_يمبيديد_ميتريكس_ونيت_ونيت_ميتا": "aws_embedded_metrics.unit.UnitMeta",
    "اوس_يمبيديد_ميتريكس_يكسيبتيونس_ديمينسيون_ضبط_يكسيديد_خطأ": "aws_embedded_metrics.exceptions.DimensionSetExceededError",
    "اوس_يمبيديد_ميتريكس_يكسيبتيونس_ينفاليد_تيميستامب_خطأ": "aws_embedded_metrics.exceptions.InvalidTimestampError",
    "اوس_يمبيديد_ميتريكس_يكسيبتيونس_ينفاليد_ديمينسيون_خطأ": "aws_embedded_metrics.exceptions.InvalidDimensionError",
    "اوس_يمبيديد_ميتريكس_يكسيبتيونس_ينفاليد_متري_خطأ": "aws_embedded_metrics.exceptions.InvalidMetricError",
    "اوس_يمبيديد_ميتريكس_يكسيبتيونس_ينفاليد_ناميسباك_خطأ": "aws_embedded_metrics.exceptions.InvalidNamespaceError",
    "اوس_يمبيديد_ميتريكس_ينفيرونمينت_افتراضي_ينفيرونمينت_افتراضي_ينفيرونمينت": "aws_embedded_metrics.environment.default_environment.DefaultEnvironment",
    "اوس_يمبيديد_ميتريكس_ينفيرونمينت_افتراضي_ينفيرونمينت_افتراضي_ينفيرونمينت_بروب": "aws_embedded_metrics.environment.default_environment.DefaultEnvironment.probe",
    "اوس_يمبيديد_ميتريكس_ينفيرونمينت_افتراضي_ينفيرونمينت_افتراضي_ينفيرونمينت_جلب_اسم": "aws_embedded_metrics.environment.default_environment.DefaultEnvironment.get_name",
    "اوس_يمبيديد_ميتريكس_ينفيرونمينت_افتراضي_ينفيرونمينت_افتراضي_ينفيرونمينت_جلب_سجل_جمّع_اسم": "aws_embedded_metrics.environment.default_environment.DefaultEnvironment.get_log_group_name",
    "اوس_يمبيديد_ميتريكس_ينفيرونمينت_افتراضي_ينفيرونمينت_افتراضي_ينفيرونمينت_جلب_سينك": "aws_embedded_metrics.environment.default_environment.DefaultEnvironment.get_sink",
    "اوس_يمبيديد_ميتريكس_ينفيرونمينت_افتراضي_ينفيرونمينت_افتراضي_ينفيرونمينت_جلب_نوع": "aws_embedded_metrics.environment.default_environment.DefaultEnvironment.get_type",
    "اوس_يمبيديد_ميتريكس_ينفيرونمينت_افتراضي_ينفيرونمينت_افتراضي_ينفيرونمينت_كونفيجور_كونتيكست": "aws_embedded_metrics.environment.default_environment.DefaultEnvironment.configure_context",
    "اوس_يمبيديد_ميتريكس_ينفيرونمينت_لامبدا_ينفيرونمينت_جلب_ينف": "aws_embedded_metrics.environment.lambda_environment.get_env",
    "اوس_يمبيديد_ميتريكس_ينفيرونمينت_لامبدا_ينفيرونمينت_لامبدا_ينفيرونمينت": "aws_embedded_metrics.environment.lambda_environment.LambdaEnvironment",
    "اوس_يمبيديد_ميتريكس_ينفيرونمينت_لامبدا_ينفيرونمينت_لامبدا_ينفيرونمينت_بروب": "aws_embedded_metrics.environment.lambda_environment.LambdaEnvironment.probe",
    "اوس_يمبيديد_ميتريكس_ينفيرونمينت_لامبدا_ينفيرونمينت_لامبدا_ينفيرونمينت_جلب_اسم": "aws_embedded_metrics.environment.lambda_environment.LambdaEnvironment.get_name",
    "اوس_يمبيديد_ميتريكس_ينفيرونمينت_لامبدا_ينفيرونمينت_لامبدا_ينفيرونمينت_جلب_سجل_جمّع_اسم": "aws_embedded_metrics.environment.lambda_environment.LambdaEnvironment.get_log_group_name",
    "اوس_يمبيديد_ميتريكس_ينفيرونمينت_لامبدا_ينفيرونمينت_لامبدا_ينفيرونمينت_جلب_سينك": "aws_embedded_metrics.environment.lambda_environment.LambdaEnvironment.get_sink",
    "اوس_يمبيديد_ميتريكس_ينفيرونمينت_لامبدا_ينفيرونمينت_لامبدا_ينفيرونمينت_جلب_نوع": "aws_embedded_metrics.environment.lambda_environment.LambdaEnvironment.get_type",
    "اوس_يمبيديد_ميتريكس_ينفيرونمينت_لامبدا_ينفيرونمينت_لامبدا_ينفيرونمينت_كونفيجور_كونتيكست": "aws_embedded_metrics.environment.lambda_environment.LambdaEnvironment.configure_context",
    "اوس_يمبيديد_ميتريكس_ينفيرونمينت_لوكال_ينفيرونمينت_لوكال_ينفيرونمينت": "aws_embedded_metrics.environment.local_environment.LocalEnvironment",
    "اوس_يمبيديد_ميتريكس_ينفيرونمينت_لوكال_ينفيرونمينت_لوكال_ينفيرونمينت_بروب": "aws_embedded_metrics.environment.local_environment.LocalEnvironment.probe",
    "اوس_يمبيديد_ميتريكس_ينفيرونمينت_لوكال_ينفيرونمينت_لوكال_ينفيرونمينت_جلب_اسم": "aws_embedded_metrics.environment.local_environment.LocalEnvironment.get_name",
    "اوس_يمبيديد_ميتريكس_ينفيرونمينت_لوكال_ينفيرونمينت_لوكال_ينفيرونمينت_جلب_سجل_جمّع_اسم": "aws_embedded_metrics.environment.local_environment.LocalEnvironment.get_log_group_name",
    "اوس_يمبيديد_ميتريكس_ينفيرونمينت_لوكال_ينفيرونمينت_لوكال_ينفيرونمينت_جلب_سينك": "aws_embedded_metrics.environment.local_environment.LocalEnvironment.get_sink",
    "اوس_يمبيديد_ميتريكس_ينفيرونمينت_لوكال_ينفيرونمينت_لوكال_ينفيرونمينت_جلب_نوع": "aws_embedded_metrics.environment.local_environment.LocalEnvironment.get_type",
    "اوس_يمبيديد_ميتريكس_ينفيرونمينت_لوكال_ينفيرونمينت_لوكال_ينفيرونمينت_كونفيجور_كونتيكست": "aws_embedded_metrics.environment.local_environment.LocalEnvironment.configure_context",
    "اوس_يمبيديد_ميتريكس_ينفيرونمينت_يك_2_ينفيرونمينت_EC_2_ينفيرونمينت": "aws_embedded_metrics.environment.ec2_environment.EC2Environment",
    "اوس_يمبيديد_ميتريكس_ينفيرونمينت_يك_2_ينفيرونمينت_EC_2_ينفيرونمينت_بروب": "aws_embedded_metrics.environment.ec2_environment.EC2Environment.probe",
    "اوس_يمبيديد_ميتريكس_ينفيرونمينت_يك_2_ينفيرونمينت_EC_2_ينفيرونمينت_جلب_اسم": "aws_embedded_metrics.environment.ec2_environment.EC2Environment.get_name",
    "اوس_يمبيديد_ميتريكس_ينفيرونمينت_يك_2_ينفيرونمينت_EC_2_ينفيرونمينت_جلب_سجل_جمّع_اسم": "aws_embedded_metrics.environment.ec2_environment.EC2Environment.get_log_group_name",
    "اوس_يمبيديد_ميتريكس_ينفيرونمينت_يك_2_ينفيرونمينت_EC_2_ينفيرونمينت_جلب_سينك": "aws_embedded_metrics.environment.ec2_environment.EC2Environment.get_sink",
    "اوس_يمبيديد_ميتريكس_ينفيرونمينت_يك_2_ينفيرونمينت_EC_2_ينفيرونمينت_جلب_نوع": "aws_embedded_metrics.environment.ec2_environment.EC2Environment.get_type",
    "اوس_يمبيديد_ميتريكس_ينفيرونمينت_يك_2_ينفيرونمينت_EC_2_ينفيرونمينت_كونفيجور_كونتيكست": "aws_embedded_metrics.environment.ec2_environment.EC2Environment.configure_context",
    "اوس_يمبيديد_ميتريكس_ينفيرونمينت_يك_2_ينفيرونمينت_فيتش_JSON": "aws_embedded_metrics.environment.ec2_environment.fetchJSON",
    "اوس_يمبيديد_ميتريكس_ينفيرونمينت_يك_2_ينفيرونمينت_فيتش_نص": "aws_embedded_metrics.environment.ec2_environment.fetchString",
    "اوس_يمبيديد_ميتريكس_ينفيرونمينت_ينفيرونمينت": "aws_embedded_metrics.environment.Environment",
    "اوس_يمبيديد_ميتريكس_ينفيرونمينت_ينفيرونمينت_بروب": "aws_embedded_metrics.environment.Environment.probe",
    "اوس_يمبيديد_ميتريكس_ينفيرونمينت_ينفيرونمينت_جلب_اسم": "aws_embedded_metrics.environment.Environment.get_name",
    "اوس_يمبيديد_ميتريكس_ينفيرونمينت_ينفيرونمينت_جلب_سجل_جمّع_اسم": "aws_embedded_metrics.environment.Environment.get_log_group_name",
    "اوس_يمبيديد_ميتريكس_ينفيرونمينت_ينفيرونمينت_جلب_سينك": "aws_embedded_metrics.environment.Environment.get_sink",
    "اوس_يمبيديد_ميتريكس_ينفيرونمينت_ينفيرونمينت_جلب_نوع": "aws_embedded_metrics.environment.Environment.get_type",
    "اوس_يمبيديد_ميتريكس_ينفيرونمينت_ينفيرونمينت_ديتيكتور_ريسولف_ينفيرونمينت": "aws_embedded_metrics.environment.environment_detector.resolve_environment",
    "اوس_يمبيديد_ميتريكس_ينفيرونمينت_ينفيرونمينت_ديتيكتور_ريسولف_ينفيرونمينت_تزامن": "aws_embedded_metrics.environment.environment_detector.resolve_environment_sync",
    "اوس_يمبيديد_ميتريكس_ينفيرونمينت_ينفيرونمينت_ديتيكتور_ينفيرونمينت_ذاكرة_مؤقتة": "aws_embedded_metrics.environment.environment_detector.EnvironmentCache",
    "اوس_يمبيديد_ميتريكس_ينفيرونمينت_ينفيرونمينت_كونفيجور_كونتيكست": "aws_embedded_metrics.environment.Environment.configure_context",
}

AWS_EMBEDDED_METRICS_CONSTS = {
    "اوس_يمبيديد_ميتريكس_إعداد_ينفيرونمينت_كونفيجوراتيون_بروفيدير_AGENT_يندبوينت": "aws_embedded_metrics.config.environment_configuration_provider.AGENT_ENDPOINT",
    "اوس_يمبيديد_ميتريكس_إعداد_ينفيرونمينت_كونفيجوراتيون_بروفيدير_EC2_ميتاداتا_يندبوينت": "aws_embedded_metrics.config.environment_configuration_provider.EC2_METADATA_ENDPOINT",
    "اوس_يمبيديد_ميتريكس_إعداد_ينفيرونمينت_كونفيجوراتيون_بروفيدير_ENV_VAR_بريفيكس": "aws_embedded_metrics.config.environment_configuration_provider.ENV_VAR_PREFIX",
    "اوس_يمبيديد_ميتريكس_إعداد_ينفيرونمينت_كونفيجوراتيون_بروفيدير_LOG_GROUP_NAME": "aws_embedded_metrics.config.environment_configuration_provider.LOG_GROUP_NAME",
    "اوس_يمبيديد_ميتريكس_إعداد_ينفيرونمينت_كونفيجوراتيون_بروفيدير_LOG_تدفق_NAME": "aws_embedded_metrics.config.environment_configuration_provider.LOG_STREAM_NAME",
    "اوس_يمبيديد_ميتريكس_إعداد_ينفيرونمينت_كونفيجوراتيون_بروفيدير_ديسابل_متري_يكستراكتيون": "aws_embedded_metrics.config.environment_configuration_provider.DISABLE_METRIC_EXTRACTION",
    "اوس_يمبيديد_ميتريكس_إعداد_ينفيرونمينت_كونفيجوراتيون_بروفيدير_سيرفيك_NAME": "aws_embedded_metrics.config.environment_configuration_provider.SERVICE_NAME",
    "اوس_يمبيديد_ميتريكس_إعداد_ينفيرونمينت_كونفيجوراتيون_بروفيدير_سيرفيك_TYPE": "aws_embedded_metrics.config.environment_configuration_provider.SERVICE_TYPE",
    "اوس_يمبيديد_ميتريكس_إعداد_ينفيرونمينت_كونفيجوراتيون_بروفيدير_ناميسباك": "aws_embedded_metrics.config.environment_configuration_provider.NAMESPACE",
    "اوس_يمبيديد_ميتريكس_إعداد_ينفيرونمينت_كونفيجوراتيون_بروفيدير_ينابل_DEBUG_تسجيل": "aws_embedded_metrics.config.environment_configuration_provider.ENABLE_DEBUG_LOGGING",
    "اوس_يمبيديد_ميتريكس_إعداد_ينفيرونمينت_كونفيجوراتيون_بروفيدير_ينفيرونمينت_وفيريد": "aws_embedded_metrics.config.environment_configuration_provider.ENVIRONMENT_OVERRIDE",
    "اوس_يمبيديد_ميتريكس_سيرياليزيرس_سجل_سيرياليزير_MAX_داتابوينتس_PER_متري": "aws_embedded_metrics.serializers.log_serializer.MAX_DATAPOINTS_PER_METRIC",
    "اوس_يمبيديد_ميتريكس_سيرياليزيرس_سجل_سيرياليزير_MAX_ديمينسيون_SET_SIZE": "aws_embedded_metrics.serializers.log_serializer.MAX_DIMENSION_SET_SIZE",
    "اوس_يمبيديد_ميتريكس_سيرياليزيرس_سجل_سيرياليزير_MAX_ميتريكس_PER_EVENT": "aws_embedded_metrics.serializers.log_serializer.MAX_METRICS_PER_EVENT",
    "اوس_يمبيديد_ميتريكس_كونستانتس_MAX_تيميستامب_PAST_AGE": "aws_embedded_metrics.constants.MAX_TIMESTAMP_PAST_AGE",
    "اوس_يمبيديد_ميتريكس_كونستانتس_MAX_تيميستامب_فوتور_AGE": "aws_embedded_metrics.constants.MAX_TIMESTAMP_FUTURE_AGE",
    "اوس_يمبيديد_ميتريكس_كونستانتس_MAX_داتابوينتس_PER_متري": "aws_embedded_metrics.constants.MAX_DATAPOINTS_PER_METRIC",
    "اوس_يمبيديد_ميتريكس_كونستانتس_MAX_ديمينسيون_NAME_طول": "aws_embedded_metrics.constants.MAX_DIMENSION_NAME_LENGTH",
    "اوس_يمبيديد_ميتريكس_كونستانتس_MAX_ديمينسيون_SET_SIZE": "aws_embedded_metrics.constants.MAX_DIMENSION_SET_SIZE",
    "اوس_يمبيديد_ميتريكس_كونستانتس_MAX_ديمينسيون_VALUE_طول": "aws_embedded_metrics.constants.MAX_DIMENSION_VALUE_LENGTH",
    "اوس_يمبيديد_ميتريكس_كونستانتس_MAX_متري_NAME_طول": "aws_embedded_metrics.constants.MAX_METRIC_NAME_LENGTH",
    "اوس_يمبيديد_ميتريكس_كونستانتس_MAX_ميتريكس_PER_EVENT": "aws_embedded_metrics.constants.MAX_METRICS_PER_EVENT",
    "اوس_يمبيديد_ميتريكس_كونستانتس_MAX_ناميسباك_طول": "aws_embedded_metrics.constants.MAX_NAMESPACE_LENGTH",
    "اوس_يمبيديد_ميتريكس_كونستانتس_VALID_ناميسباك_REGEX": "aws_embedded_metrics.constants.VALID_NAMESPACE_REGEX",
    "اوس_يمبيديد_ميتريكس_كونستانتس_افتراضي_ناميسباك": "aws_embedded_metrics.constants.DEFAULT_NAMESPACE",
    "اوس_يمبيديد_ميتريكس_كونستانتس_تيميستامب": "aws_embedded_metrics.constants.TIMESTAMP",
    "اوس_يمبيديد_ميتريكس_ينفيرونمينت_يك_2_ينفيرونمينت_TOKEN_ريكويست_هيدير_KEY": "aws_embedded_metrics.environment.ec2_environment.TOKEN_REQUEST_HEADER_KEY",
    "اوس_يمبيديد_ميتريكس_ينفيرونمينت_يك_2_ينفيرونمينت_TOKEN_ريكويست_هيدير_VALUE": "aws_embedded_metrics.environment.ec2_environment.TOKEN_REQUEST_HEADER_VALUE",
    "اوس_يمبيديد_ميتريكس_ينفيرونمينت_يك_2_ينفيرونمينت_TOKEN_يندبوينت": "aws_embedded_metrics.environment.ec2_environment.TOKEN_ENDPOINT",
    "اوس_يمبيديد_ميتريكس_ينفيرونمينت_يك_2_ينفيرونمينت_افتراضي_EC2_ميتاداتا_يندبوينت": "aws_embedded_metrics.environment.ec2_environment.DEFAULT_EC2_METADATA_ENDPOINT",
    "اوس_يمبيديد_ميتريكس_ينفيرونمينت_يك_2_ينفيرونمينت_ميتاداتا_ريكويست_هيدير_KEY": "aws_embedded_metrics.environment.ec2_environment.METADATA_REQUEST_HEADER_KEY",
}

IMPORT_MODULES = ['aws_embedded_metrics', 'aws_embedded_metrics.config', 'aws_embedded_metrics.config.configuration', 'aws_embedded_metrics.config.environment_configuration_provider', 'aws_embedded_metrics.constants', 'aws_embedded_metrics.environment', 'aws_embedded_metrics.environment.default_environment', 'aws_embedded_metrics.environment.ec2_environment', 'aws_embedded_metrics.environment.environment_detector', 'aws_embedded_metrics.environment.lambda_environment', 'aws_embedded_metrics.environment.local_environment', 'aws_embedded_metrics.exceptions', 'aws_embedded_metrics.logger.metric', 'aws_embedded_metrics.logger.metrics_context', 'aws_embedded_metrics.logger.metrics_logger', 'aws_embedded_metrics.logger.metrics_logger_factory', 'aws_embedded_metrics.metric_scope', 'aws_embedded_metrics.serializers', 'aws_embedded_metrics.serializers.log_serializer', 'aws_embedded_metrics.sinks', 'aws_embedded_metrics.sinks.agent_sink', 'aws_embedded_metrics.sinks.stdout_sink', 'aws_embedded_metrics.sinks.tcp_client', 'aws_embedded_metrics.sinks.udp_client', 'aws_embedded_metrics.storage_resolution', 'aws_embedded_metrics.unit', 'aws_embedded_metrics.utils', 'aws_embedded_metrics.validator']
IMPORT_CHECK = r"(?<![\w.])(?:aws_embedded_metrics)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AWS_EMBEDDED_METRICS_HELP = [
    "# aws_embedded_metrics - مكتبة aws_embedded_metrics للغة APL",
]

_AWS_EMBEDDED_METRICS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aws_embedded_metrics_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AWS_EMBEDDED_METRICS_CONSTS:
        return AWS_EMBEDDED_METRICS_CONSTS[word]
    if word in AWS_EMBEDDED_METRICS_FUNCS:
        return AWS_EMBEDDED_METRICS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AWS_EMBEDDED_METRICS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AWS_EMBEDDED_METRICS_TOKEN.sub(_aws_embedded_metrics_replace, text)
