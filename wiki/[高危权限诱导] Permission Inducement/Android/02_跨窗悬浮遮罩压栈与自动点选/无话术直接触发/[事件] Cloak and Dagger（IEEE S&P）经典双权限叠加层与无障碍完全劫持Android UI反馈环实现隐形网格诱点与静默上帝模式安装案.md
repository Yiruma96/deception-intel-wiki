# [事件] Cloak and Dagger（IEEE S&P）经典双权限叠加层与无障碍完全劫持Android UI反馈环实现隐形网格诱点与静默上帝模式安装案

* **攻击类型**：Android 高危权限诱导与 UI 反馈环劫持（利用 `SYSTEM_ALERT_WINDOW` 悬浮窗与 `BIND_ACCESSIBILITY_SERVICE` 无障碍服务两项非漏洞特殊权限，结合隐形网格侧信道、上下文感知点击劫持、上下文遮罩与熄屏输入注入实现静默提权与窃密）
* **活跃时间与地区**：2016 年 8 月 22 日研究者向 AOSP 提交漏洞报告 → 2017 年 5 月 22 日于 IEEE Symposium on Security and Privacy（S&P 2017，美国加州圣何塞，获杰出实践论文奖）公开 → 2017 年 7 月于 Black Hat USA（美国拉斯维加斯）演讲演示 · 影响全球范围主流 Android 版本（截至 2017 年 6 月 19 日，Android 5.1.1 占 32.0%、Android 6.0.1 占 31.2%、Android 7.1.2 占 7.1% 均受影响；20 人用户实验中 0/20 名受试者察觉正遭受攻击）
* **涉事软件与样本**：学术概念验证（PoC）研究样本（未公开释放 PoC 源码，研究者按需向选定安全研究人员提供；研究者另提交了一款声明上述双权限且包含未混淆任意代码下载执行能力的测试应用至 Google Play Store，数小时内即过审上架）；涉及滥用权限：`SYSTEM_ALERT_WINDOW`（`draw on top` / `draw over other apps`）、`BIND_ACCESSIBILITY_SERVICE`（`a11y` / `bind to an accessibility service`）；涉及目标服务：Google Authenticator、短信 OTP 载体、系统键盘（含 Google Keyboard）及系统设置（Settings）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：双特殊权限清单声明与 Play 商店静默过审

* **行为序列与强迫交互**：
  1. 攻击者构建恶意 Android 应用，仅在其 `AndroidManifest.xml` 中声明 `SYSTEM_ALERT_WINDOW`（悬浮窗绘制）与 `BIND_ACCESSIBILITY_SERVICE`（无障碍服务绑定）两项“特殊权限（special permissions）”。
  2. 将该恶意应用托管并发布至 Google Play Store。研究者实测提交了一款同时声明该两项权限、且内部含有未混淆“下载并执行任意代码”逻辑的演示应用，仅数小时即获 Google Play Store 审核通过。
  3. 受害者从 Play Store 安装该应用时，系统不会主动弹窗提醒或要求用户显式授予这两项特殊权限：在 Android 6 及以上版本中，安装时不展示权限列表且 `SYSTEM_ALERT_WINDOW` 对 Play Store 来源应用**自动授予**；在 Android 5 及更早版本中，安装时虽展示常规权限列表，但“draw on top”与“a11y”因被归类为“special”权限而被排除在该列表之外（应用详情甚至可能显示 `"no permission required"`，仅当用户前往 Play Store 网页端点击 `Permissions -> View details -> Others` 时才分别可见 `"draw over other apps"` 与 `"bind to an accessibility service"`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：上下文感知点击劫持与上下文遮罩诱骗开启无障碍

* **行为序列与强迫交互**：
  1. 恶意应用利用在 Play Store 安装时已自动获得的 `SYSTEM_ALERT_WINDOW` 权限，在屏幕顶层绘制恶意悬浮窗。
  2. 为绕过 Android 针对无障碍授权页实施的防遮挡机制（如利用 `FLAG_WINDOW_IS_OBSCURED` 检测触控事件是否被悬浮窗遮挡的 `"obscured flag"` 防护），研究团队设计了**上下文感知点击劫持（Context-aware clickjacking）**与**上下文遮罩（Context hiding）**两项技术，即使在 `"obscured flag"` 正确启用且无障碍开关本身不可被直接遮盖的情况下仍可奏效。
  3. 恶意应用打开系统 `Settings -> Accessibility -> Services` 界面，并在未直接拦截开关位置点击事件的前提下，利用外围悬浮层遮蔽系统上下文语义（Context hiding），配合引导用户完成常规连续点击操作（Context-aware clickjacking），诱使受害者在完全不知情的情况下点击开启该应用的无障碍服务。在 20 名受试者参与的用户实验中，没有一人意识到自己开启了恶意无障碍权限或正遭受攻击。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：隐形网格侧信道与无障碍事件窃取密码、锁屏 PIN 及 2FA 令牌

* **行为序列与强迫交互**：
  1. **隐形网格攻击（Invisible Grid Attack，仅滥用 `SYSTEM_ALERT_WINDOW`）**：即便不启用无障碍服务，恶意应用也可借“draw on top”权限与 `"obscured flag"` 侧信道机制覆盖透明触控网格，在不阻碍用户正常输入的同时实现无约束的按键记录，窃取用户输入密码、私密消息等全部键盘敲击内容。
  2. **无障碍全量按键与密码窃取**：获取 `BIND_ACCESSIBILITY_SERVICE` 后，尽管 Android 官方文档声明无障碍服务不应读取密码框内容，研究验证其仍可直接记录包括密码在内的全部按键及锁屏安全 PIN。当 Google 更新键盘应用、使密码输入时产生的无障碍事件文本变为 `"Dot"`（黑点）后，攻击者仍可通过读取每个无障碍事件附带的视图节点伪唯一 `hashcode`，预先枚举键盘所有按键控件及其 `hashcode` 映射表，从而精确还原用户实际点击的每一个密码字符。
  3. **2FA 令牌实时窃取**：恶意无障碍服务持续监听屏幕 UI 节点树变化，直接读取并外泄基于短信的验证码、Google Authenticator 及其他第三方验证器应用显示的动态双因素认证（2FA）令牌，并可扩展至广告劫持（Ad hijacking）与网页探索（Web exploration）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：隐蔽钓鱼、熄屏 PIN 注入解锁及静默安装上帝模式应用

* **行为序列与强迫交互**：
  1. **隐蔽钓鱼攻击（Stealthy Phishing，双权限组合）**：恶意应用借助悬浮窗与无障碍感知协同，在用户访问目标应用时无感切入高仿钓鱼登录界面截获凭据，随后将凭据回填或切回真实已登录状态，使受害者事后看到自己如期处于已登录状态而毫无察觉。
  2. **熄屏注入 PIN 解锁与任意后台操控（仅滥用 `BIND_ACCESSIBILITY_SERVICE`）**：在设备锁屏且保持屏幕完全关闭（while keeping the screen off）的状态下，恶意无障碍服务利用先前窃取的锁屏 PIN 自动执行输入注入完成解锁，并在黑屏状态下执行任意系统操作。
  3. **静默安装全权限“上帝模式（God-mode）”应用（双权限组合）**：虽然 Android 7.1.2 引入了部分修补（当展示应用常规权限列表时禁止悬浮窗覆盖），但该机制未覆盖“special”特殊权限及整个 `Settings` 应用。恶意应用既可通过点击劫持直接操纵授权，也可在取得无障碍权限后利用“熄屏解锁”能力在黑屏期间进入系统设置，自动点击确认安装第二款持有全部系统高危权限的“上帝模式”应用并为其开启所有权限，实现设备的完全接管。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征
* **特殊权限组合机制**：攻击链仅在应用清单中声明两项特殊权限：
  * `SYSTEM_ALERT_WINDOW`（界面名称：`draw on top` / `draw over other apps`）
  * `BIND_ACCESSIBILITY_SERVICE`（界面名称：`a11y` / `bind to an accessibility service`）
* **防护机制绕过技术细节**：
  * **绕过 `obscured flag` 触控遮挡检测**：通过不遮挡目标按钮本身而只遮蔽周围上下文信息（Context hiding）并结合动态状态感知（Context-aware clickjacking），绕开系统在目标控件被覆盖时触发的触控安全拦截，同时利用 `"obscured flag"` 作为信息侧信道构造隐形网格（Invisible Grid Attack）。
  * **绕过 Google Keyboard 密码脱敏（`Dot` 掩码）**：针对密码输入时无障碍事件文本被替换为 `"Dot"` 的缓解措施，利用无障碍事件对象暴露的控件节点 `hashcode`（设计上具有伪唯一性），在运行期枚举输入法键盘各按键控件的 `hashcode`，通过比对事件来源节点的 `hashcode` 逆向还原明文密码按键。
  * **绕过 Android 7.1.2 权限列表防覆盖补丁**：Android 7.1.2 仅在展示“普通权限（normal permissions）”列表时禁用上层悬浮窗，未对整个 `Settings` 应用或“特殊权限（special permissions）”授权页生效；即便未来限制部分设置页，已获取无障碍的应用仍可在熄屏后自动注入锁屏 PIN 并自行在设置界面完成全权限授权。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Cloak and Dagger: From Two Permissions to Complete Control of the UI Feedback Loop - IEEE S&P / Project Site](https://cloak-and-dagger.org)
