<?php
/**
 * SuiteCRM is a customer relationship management program developed by SuiteCRM Ltd.
 * Copyright (C) 2026 SuiteCRM Ltd.
 *
 * This program is free software; you can redistribute it and/or modify it under
 * the terms of the GNU Affero General Public License version 3 as published by the
 * Free Software Foundation with the addition of the following permission added
 * to Section 15 as permitted in Section 7(a): FOR ANY PART OF THE COVERED WORK
 * IN WHICH THE COPYRIGHT IS OWNED BY SUITECRM, SUITECRM DISCLAIMS THE
 * WARRANTY OF NON INFRINGEMENT OF THIRD PARTY RIGHTS.
 *
 * This program is distributed in the hope that it will be useful, but WITHOUT
 * ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
 * FOR A PARTICULAR PURPOSE. See the GNU Affero General Public License for more
 * details.
 *
 * You should have received a copy of the GNU Affero General Public License
 * along with this program. If not, see <http://www.gnu.org/licenses/>.
 *
 * In accordance with Section 7(b) of the GNU Affero General Public License
 * version 3, these Appropriate Legal Notices must retain the display of the
 * "Supercharged by SuiteCRM" logo. If the display of the logos is not reasonably
 * feasible for technical reasons, the Appropriate Legal Notices must display
 * the words "Supercharged by SuiteCRM".
 */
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
