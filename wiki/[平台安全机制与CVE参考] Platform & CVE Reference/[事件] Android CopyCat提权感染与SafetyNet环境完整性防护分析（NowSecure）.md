# [事件] Android CopyCat提权感染与SafetyNet环境完整性防护分析（NowSecure）

* **攻击类型**：恶意提权 Root 驻留与系统级权限隔离绕过 / 移动金融与支付应用完整性校验缺失（CWE-602 Client-Side Enforcement of Server-Side Security）
* **活跃时间与地区**：2016 年（CopyCat 大规模爆发）至 2017-08-03（NowSecure 公布 Google Play 3,000 款应用实测报告） · 全球（Google Play 生态） · 定量指标：CopyCat 累计感染 `1,400 万` 台 Android 设备，其中约 `800 万` 台设备被静默 Root；2016 年 1 月行业报告显示约 `5%` 的 Android 设备处于已 Root 状态；NowSecure 抽样测试 Google Play 热门 `3,000` 款应用（包含总榜前 `600` 名、金融类 `1,000` 款及其他类别前 `1,200` 款），仅 `23` 款（`0.77%`，不足 `1%`）接入了 Google SafetyNet，其中 `22` 款调用 SafetyNet Attestation API、`1` 款仅调用 Safe Browsing API；在已接入的 `22` 款中，至少 `1` 款仅做纯本地校验、另有 `4` 款未按规范验证响应来源/SSL 证书或签名、`4` 款所集成的 SDK 在启动期仅做未核验的本地 Root 检查（直到实际交易时才执行远程校验）。
* **涉事软件与样本**：恶意软件家族 `CopyCat`；研究覆盖 Google Play `3,000` 款热门及金融应用及 Google Play Services 内置的 `SafetyNet` 四大 API（`SafetyNet Attestation API`、`SafetyNet Safe Browsing API`、`SafetyNet reCAPTCHA API`、`SafetyNet Verify Apps API`）；对照案例包括 `Android Pay` 与 `Netflix`（2017 年 5 月起禁止已 Root 设备下载其移动客户端）；原文未披露具体涉案 APK 包名或 SHA-256 哈希。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：设备感染与无感知 Root 提权驻留

* **行为序列与强迫交互**：
  1. 2016 年爆发的 Android 恶意软件 `CopyCat` 感染了 `1,400 万` 台设备，并成功对其中的约 `800 万` 台设备实施静默 Root 提权。
  2. 报告指出，终端用户往往并不知晓自己的设备已被攻陷，而被恶意 Root 或篡改的操作系统（Modified OS）本身就是受感染后的隐蔽症状。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：绕过 Android 应用沙箱隔离与权限边界

* **行为序列与强迫交互**：
  1. 获取 Root 权限后，恶意载荷获得了超越常规应用层的系统管理员权限（Root Access），能够修改操作系统或安装设备制造商原本禁止的软件。
  2. Root 过程直接绕过了标准 Android 系统内置的应用间沙箱隔离机制（例如将不同应用彼此隔离的安全边界）与权限决策约束——正如 PCI 安全标准委员会（PCI SSC）指南所警告：“绕过权限可能允许不可信的安全决策被执行，从而增加潜在攻击面”。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：高敏金融文件窃取与击键凭据记录

* **行为序列与强迫交互**：
  1. 在权限防线削弱与特权升级的组合环境下，驻留于已攻陷设备上的 Root 级恶意软件无需常规应用层敏感权限弹窗即可横向越权。
  2. 恶意软件直接尝试读取其他应用（尤其是手机银行和 `Android Pay` 等支付应用）的敏感私有文件，或通过记录用户击键（Keystrokes）窃取银行登录凭据、联系人、机密通信及其他敏感信息。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：应用侧完整性校验大面积缺位与错误实现暴露的风险敞口

* **行为序列与强迫交互**：
  1. NowSecure 对 Google Play `3,000` 款热门应用（含 `1,000` 款金融类应用、总榜前 `600` 名及其他品类前 `1,200` 名）展开检测，发现仅有 `23` 款（`0.77%`）使用了 Google SafetyNet，其中 `22` 款使用了 SafetyNet Attestation API、`1` 款仅使用了 Safe Browsing API。
  2. 在这仅有的 `22` 款调用了 Attestation API 的应用中，仍存在多类严重安全缺陷，导致恶意提权环境无法被可靠阻断：
     * **纯客户端本地校验（CWE-602）**：有 `1` 款应用仅在客户端本地执行兼容性校验而未交由服务端验证，违反了 Google 官方关于“不要直接在应用本地校验，否则无法保证校验逻辑本身未被篡改”的安全准则。
     * **SDK 启动期未验证检查**：另有 `4` 款应用集成的流行 SDK 存在双重实现——初期先在本地执行未经过签名校验的 Root 检查，直到实际发起交易时才启用带远程验证的第二套 SafetyNet Attestation API 流程。
     * **响应来源与签名核验缺失**：另有 `4` 款应用虽调用了 Attestation API，但未遵循 Google 规范核验响应确实来自 Google、未校验证书（SSL Certificate）或未验证消息签名，无法确保响应数据与请求匹配。
  3. 报告由此指出，绝大多数热门及金融应用未有效检测运行环境是否遭到 Root 篡改或驻留潜在有害应用（PHA），使 CopyCat 一类提权木马得以长期在受感染设备上窃取敏感数据；同时对比指出，`Netflix` 等对安全与 DRM 要求严格的应用已从 2017 年 5 月起禁止已 Root 设备下载。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（报告原图）：NowSecure 研究报告配图，标注在实测的 3,000 款热门 Android 应用中仅不到 1% 使用了 Google SafetyNet Attestation API](../assets/report_screenshots/p1_perm/www-nowsecure-com-dbdded4358_b30ced5b.png)

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [NowSecure (2017-08-03) — Android Apps Tested and Google SafetyNet Attestation API](https://www.nowsecure.com/blog/2017/08/03/android-apps-google-safetynet-attestation-api)
