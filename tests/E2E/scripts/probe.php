<?php
if (PHP_SAPI !== 'cli') {
    exit(1);
}
chdir('/var/www/html');
if (!is_file('config.php')) {
    fwrite(STDERR, "Configuration is absent.\n");
    exit(1);
}
require 'config.php';
mysqli_report(MYSQLI_REPORT_ERROR | MYSQLI_REPORT_STRICT);
try {
    $db = new mysqli(
        $sugar_config['dbconfig']['db_host_name'],
        $sugar_config['dbconfig']['db_user_name'],
        $sugar_config['dbconfig']['db_password'],
        $sugar_config['dbconfig']['db_name']
    );
    $query = $db->prepare('SELECT user_hash FROM users WHERE user_name = ? AND deleted = 0 AND is_admin = 1');
    $name = getenv('E2E_ADMIN_USER');
    $query->bind_param('s', $name);
    $query->execute();
    $row = $query->get_result()->fetch_assoc();
    if (empty($sugar_config['installer_locked']) || !$row ||
        !password_verify(md5(getenv('E2E_ADMIN_PASSWORD')), $row['user_hash'])) {
        throw new RuntimeException('Installation/admin checks failed');
    }
    echo json_encode([
        'installed' => true,
        'database' => 'connected',
        'admin_credentials' => 'verified',
        'php' => PHP_VERSION,
        'database_version' => $db->server_info,
        'source_sha' => trim(file_get_contents('.e2e-source-sha')),
        'site_url' => $sugar_config['site_url'],
    ], JSON_PRETTY_PRINT) . "\n";
} catch (Throwable $error) {
    fwrite(STDERR, "Installation probe failed; inspect the private container logs.\n");
    exit(1);
}
