<?php
// Use SuiteCRM's own silent installer only on this harness's fresh application volume.
if (PHP_SAPI !== 'cli') {
    exit(1);
}
chdir('/var/www/html');
if (!is_file('.e2e-source-sha')) {
    fwrite(STDERR, "Missing isolated-volume marker.\n");
    exit(1);
}
if (is_file('config.php')) {
    require 'config.php';
    if (!empty($sugar_config['installer_locked'])) {
        echo "Existing installation preserved.\n";
        exit(0);
    }
    fwrite(STDERR, "Partial installation exists; inspect it before an explicit reset.\n");
    exit(1);
}
$sugar_config_si = [
    'setup_license_accept' => true,
    'setup_db_host_name' => 'db',
    'setup_db_port_num' => '3306',
    'setup_db_database_name' => 'suitecrm',
    'setup_db_type' => 'mysql',
    'setup_db_admin_user_name' => 'suitecrm',
    'setup_db_admin_password' => getenv('E2E_DB_PASSWORD'),
    'setup_db_sugarsales_user' => 'suitecrm',
    'setup_db_sugarsales_password' => getenv('E2E_DB_PASSWORD'),
    'setup_db_username_is_privileged' => true,
    'setup_db_create_database' => false,
    'setup_db_drop_tables' => false,
    'setup_db_create_sugarsales_user' => false,
    'dbUSRData' => 'same',
    'demoData' => 'no',
    'setup_site_admin_user_name' => getenv('E2E_ADMIN_USER'),
    'setup_site_admin_password' => getenv('E2E_ADMIN_PASSWORD'),
    'setup_site_url' => getenv('E2E_BASE_URL'),
    'setup_system_name' => 'SuiteCRM E2E',
    'setup_site_sugarbeet_automatic_checks' => false,
    'setup_site_sugarbeet_anonymous_stats' => false,
    'default_language' => 'en_us',
    'default_theme' => 'SuiteP',
    'default_date_format' => 'Y-m-d',
    'default_time_format' => 'H:i',
    'default_decimal_seperator' => '.',
    'default_number_grouping_seperator' => ',',
    'default_currency_iso4217' => 'USD',
    'default_currency_name' => 'US Dollars',
    'default_currency_symbol' => '$',
    'default_export_charset' => 'UTF-8',
    'export_delimiter' => ',',
    'default_locale_name_format' => 's f l',
];
file_put_contents('config_si.php', "<?php\n\$sugar_config_si = " . var_export($sugar_config_si, true) . ";\n");
chmod('config_si.php', 0600);
$_SERVER['HTTP_HOST'] = parse_url(getenv('E2E_BASE_URL'), PHP_URL_HOST);
$_SERVER['REQUEST_URI'] = '/install.php';
$_SERVER['SERVER_SOFTWARE'] = 'Apache';
$_SERVER['SERVER_NAME'] = $_SERVER['HTTP_HOST'];
$_SERVER['SERVER_PORT'] = '80';
$_REQUEST['goto'] = 'SilentInstall';
$_REQUEST['cli'] = 'true';
$_POST['email_reminder_checked'] = false;
require 'install.php';
