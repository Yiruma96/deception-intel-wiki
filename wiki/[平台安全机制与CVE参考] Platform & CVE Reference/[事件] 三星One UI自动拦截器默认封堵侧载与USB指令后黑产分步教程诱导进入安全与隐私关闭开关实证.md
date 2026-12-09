# [事件] 三星One UI自动拦截器默认封堵侧载与USB指令后黑产分步教程诱导进入安全与隐私关闭开关实证

* **攻击类型**：高危权限诱导 · 端侧安全防护降级（拆盾）与侧载放行引导
* **活跃时间与地区**：自 One UI 6.0（Android 14）引入并在 One UI 6.1.1 新机默认开启，官方支持文档与防护解析持续更新至 2026 年 11 月 · 覆盖全球三星 Galaxy 设备用户（原文未披露单一案件感染数或涉案金额）
* **涉事软件与样本**：目标防御机制为三星 Galaxy `Auto Blocker`（自动拦截器）及 `Maximum restrictions`（最大限制），针对来自 Google Play 与 Galaxy Store 以外的非授权渠道 APK 侧载、USB 指令及设备管理器激活等风险场景

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：非官方渠道投递 APK 与系统拦截触发

* **行为序列与强迫交互**：
  1. 攻击者通过短信/即时消息、网页广告或陌生人私聊向三星 Galaxy 用户投递非官方应用商店来源的 APK 文件，声称必须安装该外部安装包才能继续使用相关服务。
  2. 在已启用（One UI 6.1.1 及后续新机默认开启）`Auto Blocker` 的设备上，用户尝试打开下载的 APK 时会直接触发系统阻断弹窗，提示无法安装该应用，从而阻断侧载链路。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（安全指南指出常见诱因为消息、广告或陌生人声称必须安装外部 APK）。

![阶段 1 实景（报告原图）：三星 Galaxy 终端 Auto Blocker 主界面实景，明确列示拦截非授权来源应用、拦截 USB 指令、拦截消息恶意图片与非官方系统更新四项核心防护](../assets/report_screenshots/p1_perm/www-samsung-com-67f2a1f1fc_6cface48.png)

#### 阶段 2：诱导进入系统“安全和隐私”菜单定位防护入口

* **行为序列与强迫交互**：
  1. 当外部 APK 安装受阻时，社工诱导往往要求用户按系统菜单层级依次进入 `Settings -> Security and privacy -> Auto Blocker`（设置 → 安全和隐私 → 自动拦截器），以解除系统对第三方安装包的封锁。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（报告原图）：三星 One UI“安全和隐私 / 更多安全设置”界面中高亮显示的 Auto Blocker（自动拦截器）入口](../assets/report_screenshots/p1_perm/www-samsung-com-67f2a1f1fc_06f84f6c.png)

#### 阶段 3：诱导手动关闭自动拦截器及最大限制开关

* **行为序列与强迫交互**：
  1. 进入 `Auto Blocker` 详情页后，诱导目标用户手动关闭顶部的总开关；若设备额外开启了 `Maximum restrictions`（最大限制，负责封锁设备管理器激活、工作资料配置及消息超链接预览等更严格防护），亦会进一步引导关闭该级限制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 3 实景（报告原图）：三星 One UI Auto Blocker 详情页顶部的总开关控件，关闭后将解除对非授权来源应用安装的默认阻断](../assets/report_screenshots/p1_perm/www-samsung-com-67f2a1f1fc_5a4abe1c.png)

#### 阶段 4：解除防线后的侧载落地与后续权限风险

* **行为序列与强迫交互**：
  1. 手动关闭 `Auto Blocker` 后，系统不再默认拦截来自浏览器或聊天工具的非授权 APK 安装与更新；若同步关闭 `Maximum restrictions`，设备管理器激活与消息链接/附件防护亦随之失效，显著扩大恶意软件落地及后续提权风险（需注意 `Auto Blocker` 与 Google Play Protect 属于彼此独立的双层控制机制）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Samsung Support: Protect Your Galaxy Device with the Auto Blocker Feature](https://www.samsung.com/us/support/answer/ANS10003636)
  * [Samsung Auto Blocker and Maximum Restrictions Protection Analysis](https://www.speedefy.com/article/samsung-auto-blocker)
