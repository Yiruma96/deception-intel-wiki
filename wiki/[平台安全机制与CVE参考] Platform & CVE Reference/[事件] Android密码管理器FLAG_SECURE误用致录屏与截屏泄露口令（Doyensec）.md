# [事件] Android密码管理器FLAG_SECURE误用致录屏与截屏泄露口令（Doyensec）

* **攻击类型**：高危权限诱导与安全窗口边界泄露 · `MediaProjection` 录屏 / 屏幕共享权限滥用结合密码管理器 `WindowManager.LayoutParams.FLAG_SECURE` 误用（Activity 与 `Fragment`/`Toast`/`Dialog`/`PopupWindow` 子窗口未继承安全标志）致明文密钥与口令泄露
* **活跃时间与地区**：2019-05（第 2 周向各厂商披露）至 2019-08-22（Doyensec 公开报告）；各受测应用修复发布时间：1Password `7.1.5`（2019-05-29）、Keeper `14.3.0`（2019-06-21）、Dashlane `6.1929.2` · 全球 · Doyensec 测试的 **4 款** Android 密码管理器在当时均被发现存在不同程度的 `FLAG_SECURE` 泄露问题（报告详述其中 3 款代表性应用）
* **涉事软件与样本**：
  * 受测目标应用：1Password for Android（`< 7.1.5`）、Keeper for Android（`< 14.3.0`）、Dashlane for Android（`< 6.1929.2`）（报告提及共测试 4 款密码管理器）
  * 录屏测试工具：`mnml`（基于 Android `MediaProjection API` 的屏幕录制应用）
  * 核心机制与权限：`WindowManager.LayoutParams.FLAG_SECURE`、`MediaProjection API`、Cloak & Dagger 攻击链、Android `Fragment` / `Spinner` / `Toast` / `Dialog` / `PopupWindow`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：诱导获取屏幕录制权限并潜伏终端

* **行为序列与强迫交互**：
  1. 攻击者通过以下任一现实攻击路径将具备 `MediaProjection` 录屏权限的恶意应用植入受害者 Android 手机：
     * **伪装投屏应用诱骗**：发布恶意投屏类应用（casting apps）并请求屏幕录制权限，利用用户通常不知道投屏应用同样具备录制完整屏幕内容能力的认知盲区获取授权；
     * **界面劫持授权（Cloak & Dagger）**：利用看似无害的恶意应用通过 Cloak & Dagger 攻击手法诱骗用户授予高危权限；
     * **绕过应用商店审查或远程推送**：通过第三方 Android 应用商店分发、绕过 Google Play 的 PHA 检测过滤器上架，或在 Man-in-the-Browser（浏览器中间人）场景中借助 Play Store 远程推送机制将恶意录屏应用下发至目标手机。
  2. 恶意应用在后台静默开启基于 `MediaProjection API` 的虚拟“非安全显示（non-secure display）”持续捕获屏幕画面。
* **真实诱骗原话 / 界面文案**：原文未披露具体诱导投屏或安装的话术文本（报告以机理概述形式指出用户通常不知投屏应用可录制其屏幕）。

#### 阶段 2：利用用户对密码管理器防截屏的安全信任触发查看/复制/生成操作

* **行为序列与强迫交互**：
  1. 受害者基于对密码管理器默认“已受防截屏/防录屏保护”的安全预期，正常打开受测密码管理器应用执行密钥核对、密码复制或新密码生成操作。
  2. **1Password 案例（Secret Key “Large Type” 视图）**：用户在账户设置（Account Settings）中使用“Large Type”功能以大字号格式展示账户的 Secret Key（该密钥与 Master Password 组合构成服务器端加密账户数据的完整加密密钥）。由于展示 Secret Key 的 `Fragment` 未受保护，导致完整 Secret Key 直接暴露在第三方录屏流中。
  3. **Keeper 案例（“Eye” 明文展示与剪贴板 `Toast`）**：当用户点击密码字段时，Keeper 会弹出包含“Copied to Clipboard”提示的 `Toast`；若用户此前点击“眼睛（Eye）”图标以明文显示密码，该 `Toast` 弹窗也会一并包含明文密码。即使后续在密码列表 Activity 上启用了 `FLAG_SECURE`（屏幕主界面被屏蔽为全黑），该 `Toast` 窗口仍因未继承安全标志而在录屏画面中清晰呈现。
  4. **Dashlane 案例（密码生成器与服务列表/自动完成浮层）**：用户在新增或编辑账户条目时使用随机密码生成功能，用于选择密码参数与展示所生成“安全”密码的窗口未正确应用 `FLAG_SECURE`；此外，由于服务列表及自动完成（autocomplete）`Fragment` 同样缺少 `FLAG_SECURE`，攻击者还可一并推断出该泄露密码所对应的目标服务名称。
* **真实诱骗原话 / 界面文案**：
  *(注：本阶段画面均为密码管理器自身功能界面及系统/应用提示弹窗在录屏流中的真实暴露，非施害方伪造话术，以下实景图展示具体泄露界面特征)*

![阶段 2 实景（报告原图）：1Password “Large Type”界面在未受 FLAG_SECURE 保护的录屏中直接泄露完整 Secret Key 明文（A3-WQFRC7-...）](../assets/report_screenshots/p1_perm/blog-doyensec-com-62bd1026fc_bbd067bf.png)

![阶段 2 实景（报告原图）：Keeper 在未启用 FLAG_SECURE 时的 PayPal 账户详情页与底部“Copied To Clipboard”Toast 均被录屏捕获明文密码](../assets/report_screenshots/p1_perm/blog-doyensec-com-62bd1026fc_e83c34aa.png)

#### 阶段 3：主 Activity 黑屏遮蔽下的二级窗口持续泄密（`FLAG_SECURE` 继承盲区）

* **行为序列与强迫交互**：
  1. 密码管理器开发者常误以为在主 `Activity` 上设置 `FLAG_SECURE` 即可对整个应用提供全局防截屏/防录屏保护。
  2. 实际上，`FLAG_SECURE` 并非全局应用属性，既不会自动覆盖到应用内的每一个 `Fragment`，也不会向下传递给该 `Activity` 派生创建的独立 `Window` 实例（如 `Spinner`、`Toast`、`Dialog`、`PopupWindow` 等原生 UI 组件）。
  3. 正如 Keeper 修复过程中的对照实测所示：当主 `Activity` 启用 `FLAG_SECURE` 后，底层 PayPal 账号详情界面在录屏流中成功显示为全黑；但底部弹出的 `Toast`（`Copied To Clipboard Et7eXD1f9#ug9SMl`）仍独立脱离 Activity 的安全窗口标志，继续将明文密码完整暴露给后台 `MediaProjection` 录屏应用。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段施害方诱骗话术。

![阶段 3 实景（报告原图）：Keeper 主 Activity 启用 FLAG_SECURE 后背景呈现全黑，但未受保护的“Copied To Clipboard”Toast 依然向录屏应用泄露明文口令](../assets/report_screenshots/p1_perm/blog-doyensec-com-62bd1026fc_e70b3472.png)

#### 阶段 4：明文密钥、站内口令与关联服务窃取

* **行为序列与强迫交互**：
  1. 恶意录屏应用通过持续捕获的屏幕视频流或截图序列，直接获取 1Password 的账户 Secret Key、Keeper 的账号明文密码，以及 Dashlane 生成的随机密码及其关联服务名。
  2. 攻击者利用窃取的明文口令与关联站点信息直接接管受害者数字账户（如支付、邮箱等高价值服务）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

Doyensec 研究揭示了 Android `WindowManager.LayoutParams.FLAG_SECURE` 在 DRM 设计初衷与安全隔离实践之间的关键机制错配：

1. **`FLAG_SECURE` 与 `MediaProjection` 虚拟显示隔离原理**：
   * `FLAG_SECURE` 最初设计用于防止 DRM 受保护内容出现在截图、录屏视频或“非安全显示（non-secure displays）”中，借此区分物理安全输出设备（如具备 DRM 安全视频输出的电视）与恶意/未签名应用通过 `MediaProjection API` 创建的虚拟屏幕。
2. **窗口作用域局限与原生控件泄密面**：
   * **非全局生效**：`FLAG_SECURE` 仅作用于明确设置了该标志的特定窗口，无法作为应用级全局开关。
   * **跨窗口不继承**：Android `Fragment` 及由 `Activity` 代为创建的其他独立 `Window` 实例（包括 `Spinner`、`Toast`、`Dialog`、`PopupWindow` 等）默认不会继承父 `Activity` 的 `FLAG_SECURE` 属性，导致“主页面全黑但弹窗/浮层/自动完成框明文裸奔”的局部绕过现象。
3. **厂商修复基线**：
   * 1Password 于 2019-05-29 发布的 `7.1.5` 版本、Keeper 于 2019-06-21 发布的 `14.3.0` 版本（同步发布官方安全公告）及 Dashlane 的 `6.1929.2` 版本均对各自泄露密钥/密码的 `Fragment` 与弹窗组件补全了安全防护。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Doyensec (2019-08-22) — Modern Android Password Managers and FLAG_SECURE Misuse](https://blog.doyensec.com/2019/08/22/modern-password-managers-flag-secure.html)
