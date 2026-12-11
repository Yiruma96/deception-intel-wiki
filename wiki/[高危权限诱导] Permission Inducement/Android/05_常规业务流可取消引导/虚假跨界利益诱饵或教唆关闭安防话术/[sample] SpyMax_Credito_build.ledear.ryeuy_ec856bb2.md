# [sample] SpyMax 伪装巴西信贷应用 Credito 滥用华为与 OPPO 组件权限并叠加三权全开样本剖析（ec856bb2）

* **攻击类型**：高危权限诱导（Android 国产厂商 OEM 组件权限定向绕过 · 无障碍实时截屏 `canTakeScreenshot` + 设备管理器 + VPN 防火墙三权全开 · `GRESSTR` 词表投毒对抗）
* **活跃时间与地区**：首次捕获于 `2025-03-31 13:23:27`（MalwareBazaar 归档，`Credito.apk`，体积 `6,082,087` 字节） · 针对巴西葡语用户、巴西联邦储蓄银行（Caixa）与加密资产钱包 · 关联母事件：[MedusaV3 与 BingoMod 与 CraxsRAT 与 SpyNote 远控木马](<./[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马.md>)
* **涉事软件与样本**：双轨伪装应用名（桌面显示 `Credito`，内部 `strings.xml#app_name` 为 `System Keyboard`，休眠单空格别名 `FirstLauncherAlias` 设 `label=" "`） · 包名 `build.ledear.ryeuy` · 恶意家族 `SpyMax / SpyNote` · `targetSdk=29` · 调试签名证书 `CN=Android Debug, OU=Android, O=US, L=US, ST=US, C=US`（SHA-256 指纹前缀 `1E:08:A9:03:AE:F9:C3:A7...`） · 攻击目标与 C2（已去活）`hxxp://170[.]238[.]45[.]42/CAIXA/`、`com.binance.dev`、`com.wallet.crypto.trustapp`、`com.tencent.mm`、`api.telegram.org/bot` · 国产 OEM 定向权限 `com.huawei.permission.external_app_settings.USE_COMPONENT`、`oplus.permission.OPLUS_COMPONENT_SAFE`、`oppo.permission.OPPO_COMPONENT_SAFE` · 三大高危服务 `AccessibilityService`（`AccessService`，`res/xml-v22/accessdiecrip.xml`）、`DeviceAdminReceiver`（`AdminReceiver`）、`VpnService`（`FirewallServices`）（Manifest 声明 35 项权限） · SHA-256 `ec856bb2a5c3359e06e672ca9effc7a22553b6ecc31936f378857c3390dd6b3d` · 样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SpyMax_ec856bb2a5c3_ec856bb2a5c3359e06e672ca9effc7a22553b6ecc31936f378857c3390dd6b3d.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyMax_ec856bb2a5c3359e.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：葡萄牙语小额信贷诱导页与换机 SIM 校验借口接触

* **行为序列与强迫交互**：
  1. 恶意应用以小额信贷服务 `Credito` 为伪装（钱袋与金币图标），安装启动后呈现蓝粉渐变波浪首屏，以葡萄牙语宣称今日仍可查询并领取信贷额度，诱导受害者点击底部绿色 `Proximo`（下一步）按钮。
  2. 包内同时批量改写正规金融设备的换机核验字符串（将品牌占位符粗暴替换为 `Credito`），构造 SIM 卡与短信验证异常借口，诱导受害者继续安装流程并放行短信、设备信息与防火墙相关权限。
* **真实诱骗原话 / 界面文案**：

> **【葡萄牙语信贷诱导页文案（本机实拍真机画面提取）】**
> * `"Credito / Creditos / Confirme para consulta os valores / Disponiveis ainda Hoje !! / Proximo"`（首屏诱导文案：「Credito / 信贷额度 / 请确认以查询金额 / 今日仍可用 !! / 下一步」）
>
> **【包内提取 SIM 换机核验与多语种催权字符串】**
> * `"Couldn't verify Credito device"` / `"Something went wrong verifying Credito phone number by SMS"` / `"Click Here to Continue installing"`（英语换机与短信验证伪装文案：「无法验证 Credito 设备 / 通过短信验证 Credito 手机号时出错 / 点击此处继续安装」）
> * `"to Allow app, disable firewall first."`（英语诱导关闭防护文案：「要允许应用，请先禁用防火墙。」）
> * `"Разрешить работу в фоновом режиме"`（俄语后台保活诱导文案：「允许在后台运行」）
> * `"Modificar configura..."` / `"Redefinir as configura..."`（葡萄牙语系统设置诱导文案：「修改设置… / 重置设置…」）

![阶段 1 实景（本机实拍）：SpyMax 样本（ec856bb2a5c3）Credito 葡萄牙语信贷额度查询诱导首屏与绿色 Proximo 按钮](../../../../assets/samples/android/ec856bb2a5c3_emu_step1.png)

#### 阶段 2：跳转系统无障碍页与国产 OEM 权限 +“三权全开”收割

* **行为序列与强迫交互**：
  1. 点击 `Proximo` 后，应用直接拉起 Android 系统 `Accessibility`（无障碍）设置页；在 `DOWNLOADED APPS` 列表中显示钱袋图标的 `Credito`（状态 `Off`），其配置描述文本伪装为 `"Allow to continue 2025"`。
  2. 单包同时声明华为（`com.huawei.permission.external_app_settings.USE_COMPONENT`）与 OPPO/OPLUS（`oplus.permission.OPLUS_COMPONENT_SAFE`、`oppo.permission.OPPO_COMPONENT_SAFE`）三项国产终端厂商专属组件权限，利用厂商组件权限与无障碍自动手势/点击（`a11y_dispatch_gesture`、`a11y_find_by_id/text`）放行后台保活。
  3. 同步启用三大高危特权服务：`AccessibilityService`（`AccessService`）、`DeviceAdminReceiver`（`AdminReceiver`，支持 `force-lock` 锁屏与 `wipe-data` 擦除数据防卸载）以及 `VpnService`（`FirewallServices` 本地 VPN 防火墙，用于阻断杀毒软件或目标银行风控通信）。
* **真实诱骗原话 / 界面文案**：

> **【无障碍服务描述字符串（包内 XML 配置提取）】**
> * `"Allow to continue 2025"`（无障碍服务授权描述：「允许以继续 2025」）

![阶段 2 实景（本机实拍）：SpyMax 样本（ec856bb2a5c3）跳转至 Android 系统 Accessibility 无障碍设置页，DOWNLOADED APPS 下列出 Credito（Off）开关](../../../../assets/samples/android/ec856bb2a5c3_emu_step2.png)

#### 阶段 3：无障碍静默实时截屏窃取银行与加密钱包资产

* **行为序列与强迫交互**：
  1. 无障碍配置文件 `res/xml-v22/accessdiecrip.xml` 开启 `canTakeScreenshot="true"`，使木马在 Android 11+ 设备上无需反复弹出 `MediaProjection` 录屏授权框即可通过无障碍接口实时静默截屏；同时 DEX 内仍保留 `mediaprojection_capture`、`virtual_display`、`type_accessibility_overlay` 与 `webview_js_interface` 能力。
  2. 攻击目标锁定巴西联邦储蓄银行（`hxxp://170[.]238[.]45[.]42/CAIXA/`）、币安（`com.binance.dev`）、Trust Wallet（`com.wallet.crypto.trustapp`）及微信（`com.tencent.mm`），通过 `api.telegram.org/bot` 或远程 IP 回传窃取凭据与屏幕数据，并在获权后可启用休眠单空格隐藏别名 `FirstLauncherAlias` 掩盖桌面图标。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **包结构与双轨身份伪装**：未加壳标准 APK（2 个 `classes.dex` 共 `6,281,204` 字节，全包 `6,082,087` 字节），桌面图标名称为 `Credito`，但 `strings.xml#app_name` 内部自称 `System Keyboard`，且预埋休眠别名 `FirstLauncherAlias (label=" ", enabled="false")`；签名采用调试密钥 `CN=Android Debug, OU=Android, O=US, L=US, ST=US, C=US`（SHA-256 指纹 `1E:08:A9:03:AE:F9:C3:A7...`）。
* **国产 OEM 定向权限与三大特权配置**：
  * **华为 / OPPO 组件权限**：`com.huawei.permission.external_app_settings.USE_COMPONENT`、`oplus.permission.OPLUS_COMPONENT_SAFE`、`oppo.permission.OPPO_COMPONENT_SAFE`（Manifest 共 35 项权限）。
  * **无障碍配置（`res/xml-v22/accessdiecrip.xml`）**：服务类 `AccessService`，声明 `canRetrieveWindowContent=true`、`canPerformGestures=true`、`canTakeScreenshot=true`，`settingsActivity="spymax.stub7.activz.servziz.ClassGen12"`，描述 `Allow to continue 2025`。
  * **设备管理与 VPN 防火墙**：`AdminReceiver`（`DeviceAdminReceiver`，包含 `force-lock` + `wipe-data`）、`FirewallServices`（`VpnService`）。
* **DEX 15 项敏感 API 与 `GRESSTR` 词表投毒**：
  * 命中高危 API：`a11y_dispatch_gesture`、`a11y_find_by_id/text`、`a11y_global_action`、`a11y_window_content`、`type_accessibility_overlay`、`mediaprojection_capture`、`virtual_display`、`vpn_service_prepare`、`device_admin_lock`、`device_admin_wipe`、`default_sms_change`、`keyguard_pin_check`、`dynamic_dex_loader`、`webview_js_interface`（另有 `READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS` 权限）。
  * **反文本分类词表投毒**：在 `strings.xml#GRESSTR` 中塞入超过 10 KB 的随机英文词与奇数数字拼接垃圾串（如 `dpihbitww...75 swordtxj...77 ...`），用以稀释静态词袋特征，干扰基于 TF-IDF 的传统文本分类模型。

---

### 来源清单（权威网页 + 真实样本归档）

* **关联事件档案**：
  * [MedusaV3 与 BingoMod 与 CraxsRAT 与 SpyNote 远控木马](<./[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马.md>)
* **真实下载样本**：
  * SHA-256：`ec856bb2a5c3359e06e672ca9effc7a22553b6ecc31936f378857c3390dd6b3d`
  * 样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SpyMax_ec856bb2a5c3_ec856bb2a5c3359e06e672ca9effc7a22553b6ecc31936f378857c3390dd6b3d.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyMax_ec856bb2a5c3359e.apk`
  * 本机持久化归档：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ec856bb2a5c3359e\ec856bb2a5c3359e06e672ca9effc7a22553b6ecc31936f378857c3390dd6b3d.apk`、`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\ec856bb2a5c3359e06e672ca9effc7a22553b6ecc31936f378857c3390dd6b3d.zip`（密码 `infected`）
