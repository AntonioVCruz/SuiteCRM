<?php
// phpcs:disable PSR1.Files.SideEffects -- This CLI bootstrap defines SuiteCRM's required entry-point constant.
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
// Complete deterministic first-run configuration through SuiteCRM's model interfaces.
if (PHP_SAPI !== 'cli') {
    exit(1);
}
chdir('/var/www/html');
// phpcs:ignore Generic.NamingConventions.UpperCaseConstantName -- SuiteCRM requires this exact legacy name.
define('sugarEntry', true);
require 'include/entryPoint.php';
$current_user = BeanFactory::newBean('Users');
$current_user->retrieve_by_string_fields(['user_name' => getenv('E2E_ADMIN_USER')]);
if (empty($current_user->id) || !$current_user->is_admin) {
    fwrite(STDERR, "The isolated administrator is missing.\n");
    exit(1);
}
$administration = BeanFactory::newBean('Administration');
$administration->retrieveSettings();
if (empty($administration->settings['system_adminwizard'])) {
    $administration->saveSetting('system', 'adminwizard', 1);
}
foreach (['timezone' => 'UTC', 'ut' => 1, 'postSilentInstallAdminWizardCompleted' => true] as $key => $value) {
    if (!$current_user->getPreference($key)) {
        $current_user->setPreference($key, $value);
    }
}
$current_user->savePreferencesToDB();
echo "First-run configuration ready.\n";
