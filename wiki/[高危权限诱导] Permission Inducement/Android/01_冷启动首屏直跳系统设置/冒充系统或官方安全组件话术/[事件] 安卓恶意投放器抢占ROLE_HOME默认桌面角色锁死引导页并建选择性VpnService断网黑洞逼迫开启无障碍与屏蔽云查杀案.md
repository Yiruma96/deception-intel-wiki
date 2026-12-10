# [事件] 安卓恶意投放器抢占ROLE_HOME默认桌面角色锁死引导页并建选择性VpnService断网黑洞逼迫开启无障碍与屏蔽云查杀案

* **攻击类型**：高危权限诱导 · 默认桌面角色劫持、选择性 VPN 断网逼迫与受限设置绕过
* **活跃时间与地区**：2025–2026 年（多起在野 Android 侧载投放与后渗透攻击实证汇总） · 全球 Android 侧载生态
* **涉事软件与样本**：
  * 代表性投放器与恶意家族链：StreamRat、Octagon（伪装巴林民防应用）、Copybara（冒充 N26 银行、内嵌 `assets/base.apk`）、SecuriDropper 等两阶段 Android Dropper 及其子载荷；
  * 核心滥用角色与系统接口：`ROLE_HOME` 默认主屏幕角色（声明 `ACTION_MAIN` + `CATEGORY_HOME` + `CATEGORY_DEFAULT`）、`VpnService`（`BIND_VPN_SERVICE`、`VpnService.prepare()`、`addDisallowedApplication()` 及仅拦截应用商店的 `addAllowedApplication("com.android.vending")` 变体）、会话式 `PackageInstaller`（`createSession` / `openSession` / `commit`）、`ACTION_MANAGE_UNKNOWN_APP_SOURCES`、`ACTION_ACCESSIBILITY_SETTINGS` 与 `ACTION_NOTIFICATION_LISTENER_SETTINGS`。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：侧载投放器落地并抢占默认桌面角色（ROLE_HOME）

* **行为序列与强迫交互**：
  1. 受害者经钓鱼页面或社交引流侧载安装伪装应用（Dropper）。
  2. Dropper 注册 Home Activity 并弹窗诱导用户将其设为「默认主屏幕应用（Default Launcher / `ROLE_HOME`）」，同时将后续的授权与子包安装步骤渲染为本地 HTML（WebView）向导页面。
  3. 抢占默认桌面后，受害者每次按下 Home 键试图退出或返回主屏，系统均会重新拉起攻击者的本地授权引导页，形成强迫停留的交互闭环。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导建立选择性 VpnService 断网黑洞

* **行为序列与强迫交互**：
  1. 在引导流程中，Dropper 同步调用 `VpnService.prepare()` 弹出系统 VPN 连接确认框，诱导用户点击批准。
  2. 本地 VPN 建立后配置全量默认路由并仅通过排除列表放行投放器自身（及指定子包或通信应用），对整机其余应用流量实施只读不转发的静默黑洞丢包。
  3. 窄域变体则专门通过 `addAllowedApplication("com.android.vending")` 仅将 Google Play 商店流量导入黑洞，在 240 秒窗口期内丢弃其通信并每 800 毫秒轮询未知来源安装权限状态。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：制造断网压迫感、阻断云查杀并拆盾释放子包

* **行为序列与强迫交互**：
  1. 整机绝大多数正常应用瞬间陷入「断网不可用」状态，投放器借常驻通知或伪造横幅制造必须完成配置方可恢复使用的交互压迫感，驱动用户继续走完「允许安装未知应用」、受限设置解除与无障碍授权步骤。
  2. 在子 APK 释放与安装的关键时间窗口内，断网黑洞物理切断了端侧安全软件与云端信誉查杀服务器的在线校验请求，形成反云端分析窗口（离线签名查杀不受此限）。
  3. 投放器利用会话式 `PackageInstaller` 流程（模拟应用商店安装路径）从隐藏资产流式安装子包，使 Android 13+ 将子包视作商店来源从而规避「受限设置」对无障碍与通知监听开关的灰显拦截。
* **真实诱骗原话 / 界面文案**：

> **【常驻通知 / 伪造安装催促横幅文案】**
> * `"complete installation"`（完成安装）
>
> **【原文转述话术】**
> * 投放器通过常驻通知或伪造「完成安装」提示横幅，将整机断网故障转化为向导压力，催促用户返回安装流程完成未知来源安装、角色授权与无障碍开启。

#### 阶段 4：获取无障碍控制后主动交还权限并转入潜伏

* **行为序列与强迫交互**：
  1. 投放器持续轮询目标无障碍服务的启用状态，一旦确认子载荷成功获取无障碍权限并启动，Dropper 立即停止本地 VPN（或等待超时自动拆除）以恢复全机正常联网和后续远控通信。
  2. 投放器随后主动释放或交还 `ROLE_HOME` 默认桌面角色，恢复原厂桌面体验以消除受害者怀疑，由子载荷接管后续凭据窃取与设备控制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **环境劫持型强迫交互架构**：区别于单一弹窗诱骗，该类投放器通过 `ROLE_HOME` 桌面接管与选择性 `VpnService` 路由黑洞的组合，同时操纵用户退出路径与设备网络可用性，并在敏感安装窗口期内主动压制云端安全验包。
* **多阶段隐藏与解限协同**：配套样本常结合 `PackageInstaller` 会话式安装绕过 Android 13+ 受限设置，并将子包加密藏匿于 `assets/` 或异常长路径中以规避静态扫描；部分家族在完成提权后立即撤销临时桌面与 VPN 状态以最小化取证痕迹。
* **端侧检测与防御思路**：针对非桌面美化类侧载应用，建立跨组件行为关联策略——重点监控同一应用同时声明 `CATEGORY_HOME`（或请求 `ROLE_HOME`）、调用 `PackageInstaller` / `ACTION_MANAGE_UNKNOWN_APP_SOURCES`、拉起无障碍设置并开启仅排除自身（或仅捕获 `com.android.vending`）且无实际数据包转发路径的 `VpnService` 实例，发现即中止其 VPN 隧道与默认桌面角色。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Dozens of Android VPN Apps Abuse BIND_VPN_SERVICE & Traffic Manipulation Mechanics - Tripwire](https://www.tripwire.com/state-of-security/dozens-of-android-vpn-apps-fail-to-protect-users-privacy-study-reveals)
  * [Android Malware Post-Exploitation: Default-Home Role Persistence & Selective VpnService Blackhole Coercion - HackTricks](https://hacktricks.wiki/en/generic-methodologies-and-resources/basic-forensic-methodology/android-malware-post-exploitation.html)
