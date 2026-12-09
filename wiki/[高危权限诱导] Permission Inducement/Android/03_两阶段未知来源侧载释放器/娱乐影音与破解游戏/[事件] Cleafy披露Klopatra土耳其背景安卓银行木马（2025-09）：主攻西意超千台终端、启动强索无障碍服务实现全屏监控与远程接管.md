# [事件] Cleafy披露Klopatra土耳其背景安卓银行木马（2025-09）：主攻西意超千台终端、启动强索无障碍服务实现全屏监控与远程接管

* **攻击类型**：高危权限诱导与隐蔽远程接管（盗版 IPTV 释放器诱骗开启未知来源侧载，安装后强索 Android 无障碍服务，结合动态覆盖层钓鱼、防卸载拦截及夜间黑屏 Hidden VNC 实施账户接管 ATO）
* **活跃时间与地区**：2025 年 3 月起出现早期构建版本（自 2025 年 3 月以来已追踪近 40 个不同构建版本，经历初始版、引入 Virbox 商业加壳中间版、叠加 NP Manager 字符串加密近期版三代演进），2025 年 8 月下旬由 Cleafy 发现活跃战役，2025 年 9 月 30 日公开披露 · 主要针对西班牙与意大利移动银行用户（测试服务器另见格鲁吉亚、科威特、卡塔尔少量测试节点），幕后团伙为土耳其语犯罪组织 · 两大主僵尸网络合计已攻陷超过 3,000 台设备（结论中确认逾 1,000 名活跃受害者；截至 2025 年 9 月 22 日 C2 节点自增 ID 最大计数分别为 `adsservices[.]uk` 2,433、`adsservice2[.]org` 495、`141[.]98.11.227` 214 及测试服 `guncel-tv-player-lnat[.]com` 194）
* **涉事软件与样本**：
  * **伪装载体**：盗版 IPTV 流媒体应用 `"Mobdro Pro IP TV + VPN"`（通过第三方非官方渠道分发以绕过 Google Play 审核）
  * **恶意家族**：Klopatra（以 2025 年 3 月早期样本中内嵌签名证书名称命名；私有僵尸网络运营，无公开 MaaS 售卖）
  * **C2 基础设施**：`adsservices[.]uk`（源 IP `141[.]98.11.80`，立陶宛 UAB Host Baltic ASN 206805）、`adsservice2[.]org`（源 IP `141[.]98.11.69`，立陶宛 UAB Host Baltic）、`141[.]98.11.227`（立陶宛 UAB Host Baltic）、测试/预演服务器 `guncel-tv-player-lnat[.]com`（源 IP `37[.]114.60.174` / IOC 表另记 `37[.]114.50.174`，德国 Vtion Group ASN 39367）；主域名均曾套用 Cloudflare 代理隐藏源站 IP
  * **样本 SHA-256（报告披露全部 30 个关联样本哈希）**：`ecf0a143df1c42b3395a6654aa025945378868442e6e0ea3819d943ab42f37d8`、`d6cd1f369e89692feb2593a4f49bf67b2386df533a551915d8949fd709a0f35a`、`9893bec37c8c85e36f9a26766ae63c3cf52d2efe6946f02e16a7b0d68b11011e`、`b77879e4525031879c031d69ffac606d70680a3f06613dd418ee7c656046fbe5`、`e2b9aa6a5febde1bba371dbed3b04909a222b765cf04ccb12547a9efb5a0dd50`、`455910bf83c07cb9e3d3fd1a8c3b4d9ceec96a0c81e9d2804ecebfb177c8c97f`、`79f40993850ebed38a4091f771cdbf327a2143bb17f66af89e6fcb717f3ec0bf`、`6769da8d5d2c5e57e018234b7dcbc9514a1f2b9ac7cfb42f7c3f55af9f23bad8`、`e07392df7484aeafad61af6d0a75a9af874183434181bfb8aab843c8dea87e63`、`0fd9c2e09e05ce59e90f5d373edb7f1d8199a965fbad989651b9ddaa95900dcf`、`85b05cb1268c6002a6bedb855ad5983eee7b1f084728943bd18d19fcfd9c7d85`、`02ac34edfacbb3b1dd731ff305846b5bedfdbcaaf11a00f446efd8d0c009788d`、`3f972448cf4fdf8938b56c0627a2e274e3c9968b0212975eadda8e4de7ab782e`、`683746b5da267b80795746d5e14b3fbf33d19fb4f39181fb63d28715edcb5d36`、`e27ba9efe44ef0d08128f80b010854670e77761b32160036465ac25b75723dce`、`1377664fea7ce3745feeddd30c1498ca98081ad7399f36b7c00e91d733f5211f`、`6ddb8562e7f1371c3436b983b96930ce75e218e73680f332d9589da96ac2063d`、`2b8206be0f4e62d2d303668775758784787d6674c408a1ce706181ab96362d3e`、`37119c69ce4f9d68e0ebeb6de99393738144966b130518ed1679c7203f8999ab`、`451a82fe018dd72cc145e5ad6c21ad955844fe8b33fd1cb23bbf76766ec6a34c`、`d5fe92a103f643735d42e6070dc3fcc28f15e2cef488dae42ca235a061bc836a`、`0add6a2853c526843de97234ba1f4db4ab1136ce898189a068486d1e5d1f33e0`、`57d3198b481f8096a3aac8d3a6da15636369c1a5021a775c2a25fceaa5bbc075`、`4c6939f639873cdc706144a263b7f11087283ff27289f2131c6f45654b00c1bb`、`073014cfda7bc8cf54219ef7c05eefe8f8c49c063c2857790a89e34dcdfdb455`、`0ae8c721bf5240966b7275875c42f789dc922cc1a7e4cef7af2827a2aa171b8b`、`72a3541a456f7ec3d9de6656c5b9640c8ffd28c5571c5cdfb17d65613c643f84`、`a045d8b62bbf4cdcfbd449a994958c1e051d06c0d888e0936838fff4be47aefc`、`1d580642b5bfe53bef632cce7d2db7fe141351e0c02b11a2589c2482a5f63ed2`、`3dd5b08c0b942912d2fc65c070894466a8fa356a22a768869af14ae90e8f2ad0`
  * **高危权限**：`REQUEST_INSTALL_PACKAGES`、Android 无障碍服务（Accessibility Services）、电池优化豁免（`pil_opt`）、通知管理权限（`bildirim_izin`）、悬浮覆盖与全局手势导航控制

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：盗版 IPTV 释放器伪装投放与未知来源侧载诱导

* **行为序列与强迫交互**：
  1. 攻击者迎合用户免费观看高清电视的需求，将初始 Dropper 伪装为名为 `"Mobdro Pro IP TV + VPN"` 的盗版流媒体应用，通过第三方非官方渠道向西班牙与意大利用户投放，绕过 Google Play 商店审核。
  2. Dropper 内部采用「JSON Packer」技术将真正的恶意载荷藏匿于资源文件中以逃避静态查杀；首次启动后，其唯一核心任务是引导用户授予 `REQUEST_INSTALL_PACKAGES`（安装未知来源应用）权限。
  3. 界面以极简交互呈现“继续安装（continue with the installation）”按钮，用户点击后直接跳转至 Android 系统设置页面并按指引启用权限；权限获批后，Dropper 静默释放并安装 Klopatra 主载荷。
* **真实诱骗原话 / 界面文案**：

> **【Dropper 伪装应用名称与安装引导按钮文案】**
> * 伪装应用名：`"Mobdro Pro IP TV + VPN"`
> * 引导按钮：`"continue with the installation"`（“继续安装”）

#### 阶段 2：安装后密集索权与强索 Android 无障碍服务

* **行为序列与强迫交互**：
  1. 主载荷 Klopatra 安装并启动后，立即向用户请求一系列设备权限，并将 **Android 无障碍服务（Accessibility Services）**作为决定整个攻击链成败的核心必选项。
  2. 一旦受害者按指引在无障碍设置中启用 Klopatra，木马即获得近乎无限制的控制权：可实时读取屏幕全部文字（银行余额、私密消息、输入瞬间可见的密码字符）、作为全量键盘记录器捕获每次点击与击键，并可模拟点击（“允许”、“转账”等按钮）与手势操作。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * Klopatra 主载荷安装完成启动后立即发起多权限申请，重点引导用户启用 Android 无障碍服务权限以完成所谓后续功能运行。

#### 阶段 3：无障碍自动自授权、电池白名单保活与反卸载对抗

* **行为序列与强迫交互**：
  1. 取得无障碍服务权限后，Klopatra 无需再等待用户配合，直接利用无障碍自动点击系统弹窗中的「Allow / OK」按钮为自身授予更多权限。
  2. 木马执行 `pil_opt` 指令自动跳转至系统电池优化设置页并将其自身加入豁免白名单，防止后台进程被系统休眠或清理。
  3. 同时开展主动自保防御：内置常见手机安全软件与杀毒应用包名硬编码清单，发现后尝试发起卸载；当受害者试图进入系统「设置（Settings）」界面查看或卸载恶意软件时，Klopatra 自动模拟按下系统返回键（`global_action_back`）将其强行弹出设置页。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段针对用户的诱导话术，相关权限放行与防卸载阻断均通过无障碍自动化执行。

#### 阶段 4：覆盖层钓鱼窃取网银凭据与锁屏 PIN/图案采集

* **行为序列与强迫交互**：
  1. Klopatra 收集设备型号、制造商、电量以及全量已安装应用清单（`paketleri_al`），并结合击键记录、剪贴板读取，将所有信息封装为 JSON、Base64 编码后回传 C2。
  2. 木马内置目标金融与加密货币应用清单，当检测到受害者打开特定银行 App 时，立即向 C2 请求定制 HTML 页面并通过 `open_enj` 指令在合法银行界面正上方弹出高仿登录覆盖层对话框，诱骗输入账号密码并即时回传。
  3. 攻击者同步记录并提取受害者设备的解锁 PIN 码或手势图案，由人工操作员在 C2 面板的 `bot_notu`（Bot 备注）字段手工标注归档（例如 `"7k atılan piç şifre z"`、`"desen M"`、`"4758"`、`"12369"` 等），用于后续解锁手机实施人工操作。
* **真实诱骗原话 / 界面文案**：原文未披露定制银行 HTML 覆盖层中的具体局部文本，其外观完全仿照对应西班牙及意大利主流银行应用登录页。

#### 阶段 5：夜间黑屏 Hidden VNC 静默解锁与账户接管（ATO）

* **行为序列与强迫交互**：
  1. Cleafy 事件响应与遥测还原显示，Klopatra 操作员高度偏好在受害者所在时区的**夜间时段**动手——此时受害者处于熟睡状态且手机通常处于插电充电与联网状态。
  2. **环境静默校验**：木马首先调用 `BatteryManager` 确认设备正在充电，并调用 `PowerManager.isInteractive()` 验证屏幕已熄灭且机主无交互。
  3. **黑屏伪装激活**：C2 下发 `action_blackscreen` 指令，将屏幕亮度降至零（`screenBrightness = 0.0f`）并覆上一层全黑遮罩（`R.drawable.blsc`），使手机外观看起来完全处于锁屏/关机状态。
  4. **真机接管转账**：操作员利用先前记录在 `bot_notu` 中的锁屏密码发送 `unlock_pin` 解锁设备，再通过 `open_app` 启动目标银行应用，并开启 Hidden VNC（`start_hvnc`）在黑屏掩护下手动操控界面、添加新收款人并连续发起多笔即时转账（Instant Bank Transfers），趁机主熟睡清空账户。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面话术，全程在黑屏遮罩掩护下于用户无感知状态下静默完成。

---

### 真实样本静态逆向与代码对抗特征

* **商业级保护与 Native 化架构**：
  * **Virbox + Native 汇编库**：不同于常规仅停留在 Java/Kotlin 层的银行木马，Klopatra 将核心逻辑下沉至 C/C++ Native 库并集成商业软件保护方案 **Virbox**，附加反调试、运行时完整性校验与模拟器检测，极大提高逆向与沙箱检测门槛。
  * **NP Manager 字符串加密**：近期构建版本进一步叠合公开工具 NP Manager 的字符串加密例程形成多层防护。
* **土耳其语开发与运维指纹**：
  * **源码标识符**：反编译早期未加壳测试版（"Rosetta Stone" 样本）发现核心远程命令分发函数命名为 `ArkaUcKomutIsleyicisi`（土耳其语，意为“后端命令处理器”），且大量中间代指令直接采用土耳其语命名（如 `paketleri_al` 获取包名、`veri_gonder` 发送数据、`yazi_gonder` 发送文本、`ses_kapat` 静音、`bildirim` 伪造通知、`pil_opt` 电池优化、`diger_uyg` 系统设置）。
  * **C2 响应 JSON 字段**：`etiket`（版本标签）、`favori_durumu`（高价值目标星标）、`bot_notu`（操作员手工备注，直接留存如 `"7k atılan piç şifre z"`——意指尝试 7,000 欧元转账失败、设备锁屏图案为 Z 形——及 `"desen M"` 等手工欺诈记录）。
* **跨三代演进全量 C2 指令映射**：
  * **交互模拟**：`action_click` / `click_by_id_press_long`、`action_long_click` / `click_by_id_click`、`click_coord` / `swipe`、`action_edit_text` / `click_by_id_and_text`、`action_custom_gesture` / `swipe_with_list`、`unlock_pin` / `type_and_enter`、`yazi_gonder` / `send_text_to_view`
  * **系统导航与设备控制**：`global_action_back`、`global_action_home`、`global_action_recents` / `open_recents`、`swipe_up/down/left/right`、`action_screen_on` / `device_lock_screen`、`start_hvnc` / `screen_control`、`stop_hvnc` / `screen_off`、`ses_kapat` / `unlock`
  * **数据窃取与屏幕串流**：`veri_gonder` / `get_device_info`、`paketleri_al` / `kill_activity`、`start_record_gesture` / `stop_record_gesture`、`start_vnc` / `stop_vnc` / `screen_dump` / `screen_on`、`take_screenshot`
  * **覆盖层与权限操控**：`action_blackscreen` / `action_blackscreen2` / `send_sms_by_name`、`open_enj` / `open_url`、`enj_switch` / `get_permission`、`bildirim` / `open_app`、`bildirim_izin` / `open_app_by_name`、`izin_switch` / `change_permission`、`diger_uyg` / `open_settings`、`pil_opt` / `open_notifications`、`logcat`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Klopatra: exposing a new Android banking trojan operation with roots in Turkey - Cleafy](https://www.cleafy.com/cleafy-labs/klopatra-exposing-a-new-android-banking-trojan-operation-with-roots-in-turkey)
* [Broadcom: New Android malware Klopatra](https://www.broadcom.com/support/security-center/protection-bulletin/new-android-malware-klopatra)
