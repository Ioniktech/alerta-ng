#!/usr/bin/env python

import os

import setuptools


def read(filename):
    return open(os.path.join(os.path.dirname(__file__), filename)).read()


def get_version():
    """Single source of truth for the version: alerta/version.py.

    Parsed rather than imported, so that building the package does not
    require its runtime dependencies to be installed first.
    """
    for line in read(os.path.join('alerta', 'version.py')).splitlines():
        if line.startswith('__version__'):
            return line.split("'")[1]
    raise RuntimeError('unable to find __version__ in alerta/version.py')


setuptools.setup(
    name='alerta-ng-server',
    version=get_version(),
    description='Alerta-ng server WSGI application (a fork of alerta-server)',
    long_description=read('README.md'),
    long_description_content_type='text/markdown',
    url='https://github.com/ospo-ionik/alerta-ng',
    project_urls={
        'Mastodon': 'https://mastodon.social/@ospo_ionik',
    },
    license='Apache License 2.0',
    author='OSPO Ioniktech',
    author_email='ospo@ioniktech.io',
    packages=setuptools.find_packages(exclude=['tests']),
    install_requires=[
        'bcrypt',
        'blinker',
        'cryptography>=50.0.0',
        'defusedxml',
        'Flask>=3.1.3',
        'Flask-Compress>=1.4.0',
        'Flask-Cors>=6.0.0',
        'mohawk',
        'PyJWT>=2.15.0',
        'pyparsing',
        'python-dateutil',
        'pytz',
        'PyYAML>=6.0.1',
        'requests>=2.33.0',
        'requests-hawk',
        'sentry-sdk[flask]>=2.8.0',
        'Werkzeug>=3.1.9',
    ],
    extras_require={
        'mongodb': ['pymongo>=4.18.3'],
        'postgres': ['psycopg2>=2.9.11']
    },
    include_package_data=True,
    zip_safe=False,
    entry_points={
        'console_scripts': [
            'alertad = alerta.commands:cli'
        ],
        'alerta.plugins': [
            'remote_ip = alerta.plugins.remote_ip:RemoteIpAddr',
            'reject = alerta.plugins.reject:RejectPolicy',
            'heartbeat = alerta.plugins.heartbeat:HeartbeatReceiver',
            'blackout = alerta.plugins.blackout:BlackoutHandler',
            'acked_by = alerta.plugins.acked_by:AckedBy',
            'escalate = alerta.plugins.escalate:EscalateSeverity',
            'forwarder = alerta.plugins.forwarder:Forwarder',
            'timeout = alerta.plugins.timeout:TimeoutPolicy'
        ],
        'alerta.webhooks': [
            'cloudwatch = alerta.webhooks.cloudwatch:CloudWatchWebhook',
            'grafana = alerta.webhooks.grafana:GrafanaWebhook',
            'graylog = alerta.webhooks.graylog:GraylogWebhook',
            'newrelic = alerta.webhooks.newrelic:NewRelicWebhook',
            'pagerduty = alerta.webhooks.pagerduty:PagerDutyWebhook',
            'pingdom = alerta.webhooks.pingdom:PingdomWebhook',
            'prometheus = alerta.webhooks.prometheus:PrometheusWebhook',
            'riemann = alerta.webhooks.riemann:RiemannWebhook',
            'serverdensity = alerta.webhooks.serverdensity:ServerDensityWebhook',
            'slack = alerta.webhooks.slack:SlackWebhook',
            'stackdriver = alerta.webhooks.stackdriver:StackDriverWebhook',
            'telegram = alerta.webhooks.telegram:TelegramWebhook'
        ]
    },
    keywords='alert monitoring system wsgi application api',
    classifiers=[
        'Development Status :: 5 - Production/Stable',
        'Environment :: Web Environment',
        'Environment :: Plugins',
        'Framework :: Flask',
        'Intended Audience :: Information Technology',
        'Intended Audience :: System Administrators',
        'Intended Audience :: Telecommunications Industry',
        'License :: OSI Approved :: Apache Software License',
        'Programming Language :: Python :: 3.12',
        'Programming Language :: Python :: 3.13',
        'Programming Language :: Python :: 3.14',
        'Topic :: System :: Monitoring',
    ],
    python_requires='>=3.12,<3.15'
)
