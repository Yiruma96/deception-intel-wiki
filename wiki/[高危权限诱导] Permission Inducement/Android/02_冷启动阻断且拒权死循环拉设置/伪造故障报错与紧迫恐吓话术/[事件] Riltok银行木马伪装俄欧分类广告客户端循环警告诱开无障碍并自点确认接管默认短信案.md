# [事件] Riltok银行木马伪装俄欧分类广告客户端循环警告诱开无障碍并自点确认接管默认短信案

* **攻击类型**：Android 移动银行木马与高危权限诱导（短信钓鱼引流 + 未知来源侧载 + 死循环假故障警告逼开无障碍服务 + 自动点击接管默认短信角色与设备管理器 + 仿冒覆盖层与网页注入窃密）
* **活跃时间与地区**：2018 年 3 月首次发现（俄罗斯） → 2018 年 11 月扩展至英国市场 → 2019 年 1 月扩展至意大利与法国市场 → 2019 年 6 月 Kaspersky 公开披露 · 受害者高度集中于俄罗斯（超过 90%），法国位居第二（4%），意大利、乌克兰与英国并列第三，另有少量分布于德国、西班牙、罗马尼亚、哈萨克斯坦、美国、印度与土耳其等地。
* **涉事软件与样本**：
  * **伪装应用与品牌**：俄罗斯分类广告应用 **Avito**、**Youla**，英国 **Gumtree**（`Gumtree.apk`），意大利 **Subito**（`Subito.apk`），法国 **Leboncoin**（`Leboncoin.apk`），另有个别样本伪装为票务查询服务客户端、Android 应用商店及 **Play Market / Google Play Services**（包名 `com.googleplay`，桌面显示名 `Play Market`，无障碍服务名拼写混淆为 `Google Servises`，设备管理器名称 `Play Market Admin`，通知渠道名 `Google channel`）
  * **恶意家族与核心库**：`Riltok`（Kaspersky 检出名 `Trojan-Banker.AndroidOS.Riltok`，以 APK 内置原生动态库 `librealtalk-jni.so` 得名）
  * **签名证书（实测实样 `bbc268ca63ee`）**：`Common Name: Android Debug, Organization: Android, Country: US`
  * **高危权限与系统角色**：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`ROLE_SMS`（默认短信应用）、`CALL_PHONE`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`
  * **钓鱼分发与 C2 域名/IP**：
    * 短信诱饵分发域：`youlabuy[.]ru`、`youla-protect[.]ru`、`gumtree[.]cc`、`subito-a[.]pw`、`subitop[.]pw`、`m-leboncoin[.]top`、`leboncoin-le[.]com`
    * 报告披露 C2 IP：`100.51.100.00`、`108.62.118.131`、`172.81.134.165`、`172.86.120.207`、`185.212.128.152`、`185.212.128.192`、`185.61.000.108`、`185.61.138.108`、`185.61.138.37`、`188.209.52.101`、`5.206.225.57`
    * 报告披露 C2 / 仿冒域名：`alr992.date`、`avito-app.pw`、`backfround2.pw`、`background1.xyz`、`blacksolider93.com`、`blass9g087.com`、`brekelter2.com`、`broplar3hf.xyz`、`buy-youla.ru`、`cd78cg210xy0.com`、`copsoiteess.com`、`farmatefc93.org`、`firstclinsop.com`、`holebrhuhh3.com`、`holebrhuhh45.com`、`karambga3j.net`、`le22999a.pw`、`leboncoin-bk.top`、`leboncoin-buy.pw`、`leboncoin-cz.info`、`leboncoin-f.pw`、`leboncoin-jp.info`、`leboncoin-kp.top`、`leboncoin-ny.info`、`leboncoin-ql.top`、`leboncoin-tr.info`、`myyoula.ru`、`sell-avito.ru`、`sell-youla.ru`、`sentel8ju67.com`、`subito-li.pw`、`subitop.pw`、`web-gumtree.com`、`whitehousejosh.com`、`whitekalgoy3.com`、`youlaprotect.ru`
  * **样本 SHA-256 哈希**：
    * `bbc268ca63eeb27e424fec1b3976bab550da304de18e29faff94d9057b1fa25a`（本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Riltok_bbc268ca63eeb27e.apk`）
    * `0497b6000a7a23e9e9b97472bc2d3799caf49cbbea1627ad4d87ae6e0b7e2a98`
    * `417fc112cd0610cc8c402742b0baab0a086b5c4164230009e11d34fdeee7d3fa`
    * `54594edbe9055517da2836199600f682dee07e6b405c6fe4b476627e8d184bfe`
    * `6e995d68c724f121d43ec2ff59bc4e536192360afa3beaec5646f01094f0b745`
    * `dc3dd9d75120934333496d0a4100252b419ee8fcdab5d74cf343bcb0306c9811`
    * `e3f77ff093f322e139940b33994c5a57ae010b66668668dc4945142a81bcc049`
    * `ebd0a8043434edac261cb25b94f417188a5c0d62b5dd4033f156b890d150a4c5`
    * `f51a27163cb0ddd08caa29d865b9f238848118ba2589626af711330481b352df`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：短信钓鱼引流与二手交易平台伪装

* **行为序列与强迫交互**：
  1. 攻击者利用已感染设备的通讯录和短信发送能力向潜在受害者群发定制化钓鱼短信，谎称自己是热门分类广告平台的买家或已通过平台“担保交易/预付款”下单付款。
  2. 2018 年 3 月起，木马主要针对俄罗斯本土用户，借助已沦陷手机向外群发仿冒 **Youla**、**Avito** 的担保交易及收款通知短信。
  3. 2018 年 11 月起，攻击者将该套伪装与分发话术移植至英国市场（`Gumtree.apk`）；2019 年 1 月进一步扩展至意大利（`Subito.apk`）与法国（`Leboncoin.apk`），按语种动态替换短信诱饵与仿冒图标。
* **真实诱骗原话 / 界面文案**：

> **【俄语市场二手交易钓鱼短信原话（英文报告译文引述）】**
> * `"%USERNAME%, I’ll buy under a secure transaction. youlabuy[.]ru/7*****3"`（“%USERNAME%，我将通过担保交易购买。youlabuy[.]ru/7*****3”）
> * `"%USERNAME%, accept 25,000 on Youla youla-protect[.]ru/4*****7"`（“%USERNAME%，请在 Youla 上查收 25,000 卢布款项 youla-protect[.]ru/4*****7”）
>
> **【英国市场 Gumtree 钓鱼短信原话】**
> * `"%USERNAME%, i send you prepayment gumtree[.]cc/3*****1"`（“%USERNAME%，我已向你发送预付款 gumtree[.]cc/3*****1”）
>
> **【意大利市场 Subito 钓鱼短信原话】**
> * `"%USERNAME%, ti ho inviato il soldi sul subito subito-a[.]pw/6*****5"`（“%USERNAME%，我已在 Subito 上给你汇款 subito-a[.]pw/6*****5”）
> * `"%USERNAME%, ti ho inviato il pagamento subitop[.]pw/4*****7"`（“%USERNAME%，我已发送付款 subitop[.]pw/4*****7”）
>
> **【法国市场 Leboncoin 钓鱼短信原话】**
> * `"%USERNAME%, je vous ai envoyé un prepaiement m-leboncoin[.]top/7*****3"`（“%USERNAME%，我已向您发送预付款 m-leboncoin[.]top/7*****3”）
> * `"%USERNAME%, j’ai fait l’avance (suivi d’un lien): leboncoin-le[.]com/8*****9"`（“%USERNAME%，我已支付预付款（附链接）：leboncoin-le[.]com/8*****9”）

![阶段 1 实景（报告原图）：Trojan-Banker.AndroidOS.Riltok 全球受害者地理分布图（俄罗斯占 90% 以上，法国占 4%，意/乌/英并列第三）](../../../../assets/report_screenshots/p1_perm/securelist-com-13d02686e2_0a51781d.png)

#### 阶段 2：仿冒网页诱导侧载安装包

* **行为序列与强迫交互**：
  1. 受害者点击钓鱼短信中的短链后，被跳转至高仿对应分类广告平台（如 Avito、Youla、Gumtree、Leboncoin、Subito）的钓鱼网页。
  2. 网页诱导受害者下载所谓的“新版移动客户端”（`Gumtree.apk`、`Subito.apk`、`Leboncoin.apk` 等，另有样本伪装成 `Play Market`）。
  3. 为完成安装，钓鱼页面引导用户在 Android 系统设置中开启“允许安装未知来源应用”（install apps from unknown sources）权限并完成侧载安装。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 仿冒分类广告网站页面向用户弹出提示，催促其下载安装所谓“新版移动应用客户端”，并指引用户在系统设置中开启“允许来自未知来源的应用”以完成安装。

#### 阶段 3：死循环假故障警告诱开无障碍并自动接管默认短信与设备管理权

* **行为序列与强迫交互**：
  1. 应用安装启动后，在部分高权限申请阶段请求 Phone、SMS 与 Contacts 等敏感权限，并立即进入无障碍权限强迫诱导流程。
  2. 根据 Kaspersky 报告与本地样本 `bbc268ca63ee` 逆向还原：在伪装 `Play Market`（包名 `com.googleplay`）的样本中，主入口 `MainActivity` 使用透明无标题栏主题（`Theme.Translucent.NoTitleBar`），启动后即调用 `hideApp()` 隐藏桌面入口并 `finish()`，同时在后台拉起 `stopWithTask="false"` 的常驻服务 `StDlgSrs`。
  3. `StDlgSrs` 启动 `Timer` 每 `1500ms` 检测一次系统 `enabled_accessibility_services` 是否包含 `com.googleplay/com.googleplay.srs.RtlkAccSrs`；一旦未开启，便以 `FLAG_ACTIVITY_NEW_TASK` 拉起不可取消的原生弹窗 `StartDialog`（`setCancelable(false)`、`setCanceledOnTouchOutside(false)`，仅提供单一 `"OK"` 按钮，无取消或跳过入口）。
  4. 该弹窗谎称 Google Play 服务已停止运行，要求用户点击 `"OK"` 跳转系统无障碍设置页（`android.settings.ACCESSIBILITY_SETTINGS`），并在列表中自行找到并启用拼写微错混淆的无障碍服务 **`Google Servises`**（`s` 替代 `c`，且 `android:description` 完全留空）。若用户忽略、按返回键或未授权即从系统设置页退回，1.5 秒定时器立即重新弹出同一警告框，形成无限死循环（`ad infinitum`）。
  5. 一旦受害者被迫开启无障碍服务，木马在 `RtlkAccSrs.onServiceConnected()` 立即执行全局返回（`performGlobalAction(1)`）离开无障碍设置页，并在系统弹出“更改默认短信应用”确认框时，通过 `AccessibilityService` 自动点击 `"Yes"` 按钮将自身设为默认短信应用，随后彻底隐藏应用图标从屏幕消失。
  6. 实测样本 `bbc268ca63ee` 获权后还会通过 `AdRequestDialog` 进一步诱导激活设备管理器权限，一旦检测到系统设备管理激活页的 `com.android.settings:id/action_button`，无障碍服务即自动模拟点击完成激活并自我最小化，构建防卸载保护。
* **真实诱骗原话 / 界面文案**：

> **【本地实样 `bbc268ca63ee` 循环假故障弹窗与无障碍清单原文（`res/values/strings.xml`）】**
> * 弹窗标题（`start_dialog_warning`）：`"Attention"`（“注意”）
> * 弹窗正文（`start_dialog_description` + `accessibilityservice_label`）：`"Unfortunately Google Play Services has stopped.\nFor the correct operation of the device select a line in the menu and self-enable: Google Servises"`（“很遗憾，Google Play 服务已停止。为使设备正常工作，请在菜单中选择一行并自行启用：Google Servises”）
> * 唯一按钮：`"OK"`（“确定”）
> * 系统无障碍列表服务名（`accessibilityservice_label`）：`"Google Servises"`（故意错拼，服务用途描述留空）
>
> **【获权后设备管理激活与状态提示原文（`res/values/strings.xml`）】**
> * 设备管理激活引导（`admin_title`）：`"Click on Activate button to secure your application."`（“点击‘激活’按钮以保护您的应用。”）
> * 获权成功提示（`dlg_acc_on_desc`）：`"Google Service was successfully enabled"`（“Google 服务已成功启用”）
> * 常驻后台通知渠道名（`oreo_channel_name`）：`"Google channel"`（“Google 渠道”）

![阶段 3 实景（本机实拍）：SHA-256 bbc268ca63ee 伪装 Play Market 申请 Phone、SMS 与 Contacts 权限界面](../../../../assets/samples/android/bbc268ca63ee_emu_step1.png)

#### 阶段 4：C2 回传、仿冒页面/覆盖层银行卡窃密与静默拦截验证码

* **行为序列与强迫交互**：
  1. 权限就绪后，Riltok 首先向 C2 相对路径 `gate.php`（后期版本为 `gating.php`）发送 `GET` 请求注册受害设备，携带参数 `ID`（由 `setPsuedoID` 基于 IMEI 伪随机生成）及 `screen`（屏幕状态 `"on"` / `"off"` / `"none"`）。
  2. 随后通过 `POST` 请求向 `report.php` 持续回传设备指纹（IMEI、手机号、国家、移动运营商、机型、是否拥有 root 权限、系统版本）、通讯录列表、已安装应用列表及收到的短信，并接收服务端下发的指令（如群发钓鱼短信）与 Web Inject 配置更新。
  3. 在后期版本中，木马一启动便在浏览器中自动打开高仿分类广告平台的钓鱼网页（如法语版 Leboncoin 钓鱼页），诱骗受害者输入账号凭据与银行卡信息并回传攻击者。
  4. 借助已开启的 `AccessibilityService`，木马持续监听全局 `AccessibilityEvent`：一旦检测到配置清单中的银行、支付或高价值应用进入前台，即叠加高仿 **Google Play** 银行卡绑定界面或对应移动银行的网页覆盖层（Web Inject），诱导用户输入完整银行卡号、有效期与 CVC 安全码；并在前端执行校验（卡号校验和、有效期、CVC 长度以及是否命中硬编码的卡号黑名单 denylist）。
  5. 若受害者尝试打开安全软件（杀毒应用）或设备安全设置页，木马通过无障碍服务强制将其最小化以阻止清理；同时对指定银行应用的消息通知实施隐藏，并利用已接管的默认短信权静默拦截银行一次性验证短信完成盗刷。
* **真实诱骗原话 / 界面文案**：

> **【本地实样 `bbc268ca63ee` 仿冒支付/网银核验页面提示原文（`res/values/strings.xml`）】**
> * 界面引导标题（`DescCaption`）：`"Enter credit card information to verify your billing data"`（“请输入信用卡信息以验证您的账单数据”）

---

### 真实样本静态逆向与代码对抗特征

* **原生层核心库 `librealtalk-jni.so`**：
  * 家族名称 `Riltok` 源自其内置原生库 `librealtalk-jni.so`，该库封装了获取 C2 服务端地址、拉取与维护默认/云端 Web Inject 配置清单、基于 `AccessibilityEvent` 包名比对已知银行/杀软名单、设置自身为默认短信应用以及通过 `getStartWebUrl` 获取启动时打开的钓鱼页 URL 等核心功能。
* **网络协议与动态配置差异**：
  * 设备注册接口：`GET /gate.php` 或 `GET /gating.php`（参数 `ID`、`screen`）。
  * 数据回传与指令通道：`POST /report.php`。
  * 俄语版与欧美版存在功能裁剪差异：多数欧美版本将默认配置文件中的银行包名清空，且未内置本地仿冒银行卡界面，主要依赖默认启动的浏览器钓鱼页与短信拦截窃密。
* **本地实样 `bbc268ca63ee` APK Manifest 与 DEX 逆向锚点**：
  * **基础属性**：包名 `com.googleplay`，`targetSdkVersion="19"`，体积 `1,011,892` 字节，未加壳（单个明文 `classes.dex`，大小 `2,283,144` 字节），Manifest 声明 26 项权限。
  * **隐身启动入口**：唯一 `LAUNCHER` Activity `com.googleplay.MainActivity` 使用 `Theme.Translucent.NoTitleBar`，在 `onCreate()` 中依次调用 `setDefaultSmsCl()`、`IntTls.startCommandService()`、`IntTls.startDialogAccessService()`、`hideApp()` 与 `finish()`，冷启动无任何正常业务界面。
  * **1500ms 循环强迫弹窗机制**：常驻服务 `com.googleplay.srs.StDlgSrs` 在 Manifest 中配置 `stopWithTask="false"`；`onStartCommand` 启动线程并由 `StDlgSrs$StartDialogAccessTimerTask` 通过 `Timer.schedule(task, 0, 1500)` 每 1.5 秒调用 `ASTls.isAccessibilitySettingsOn()` 检查 `Settings.Secure.enabled_accessibility_services` 是否包含 `com.googleplay/com.googleplay.srs.RtlkAccSrs`；未开启时调用 `IntTls.startDialogAccess()` 以 `FLAG_ACTIVITY_NEW_TASK` 重启 `com.googleplay.ds.StartDialog`。
  * **不可取消弹窗与设置跳转**：`StartDialog.showDialog()` 显式调用 `setCancelable(false)` 与 `setCanceledOnTouchOutside(false)`，仅设置单一肯定按钮 `"OK"`；`StartDialog$1.onClick()` 直接发起 `new Intent("android.settings.ACCESSIBILITY_SETTINGS")` 跳转系统无障碍列表。
  * **无障碍服务配置与防撤权/自激活**：`res/xml/service_conf.xml` 声明 `canRetrieveWindowContent="true"`、`canPerformGestures="false"`、`isAccessibilityTool="false"` 及 `flagDefault|flagReportViewIds` 且不限定 `packageNames`（全局监听）；运行时 `RtlkAccSrs.onServiceConnected()` 立即调用 `performGlobalAction(1)`（`GLOBAL_ACTION_BACK`）退出设置页，并设置 `eventTypes=-1`、`flags=17` 全量监控；随后 `handleAccessibilityEvent()`（监测 `TYPE_WINDOW_STATE_CHANGED`）触发 `adminRequest` 拉起独立进程 `com.playmarket.activities.AdminRequestDialog`（`com.googleplay.checkui.AdRequestDialog`），并通过 `handleClick()` 自动点击 `com.android.settings:id/action_button` 激活设备管理器后自我最小化。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Riltok mobile Trojan: A banker with global reach](https://securelist.com/mobile-banker-riltok/91374)
* **真实下载样本**：
  * 本地样本实测档案：`wiki/[高危权限诱导] Permission Inducement/samples/[sample] Android_Riltok_GoogleServisesTypoLoop_bbc268ca.md`
  * 完整 SHA-256：`bbc268ca63eeb27e424fec1b3976bab550da304de18e29faff94d9057b1fa25a`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Riltok_bbc268ca63eeb27e.apk`
