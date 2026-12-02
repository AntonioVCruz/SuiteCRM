<?php
// Complete deterministic first-run configuration through SuiteCRM's model interfaces.
if (PHP_SAPI !== 'cli') {
    exit(1);
}
chdir('/var/www/html');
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
