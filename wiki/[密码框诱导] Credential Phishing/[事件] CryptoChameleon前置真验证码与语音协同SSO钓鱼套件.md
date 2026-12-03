# [事件] CryptoChameleon：前置真验证码反爬与语音协同 SSO / 交易所密码框钓鱼套件

* **攻击类型**：密码框诱导
* **活跃时间与地区**：2024–2026 · 美国及全球（重点针对移动端浏览器与企业 SSO / 加密货币用户）
* **涉事软件与样本**：CryptoChameleon 钓鱼套件（PRODAFT 追踪代号 `LARVA-147` / `UNK-12`；典型仿冒域名如 `fcc-okta[.]com`，覆盖 Okta、Binance、Coinbase、Kraken、Trezor、LastPass、iCloud）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 结合短信（Smishing）、邮件与真人语音钓鱼电话（Vishing）三通道协同出击，冒充企业 IT 运维部门（如针对美国联邦通信委员会 FCC 员工）或币安/Coinbase 官方安全客服，声称账户异地登录需立即核验。 | **【企业 IT 运维 / 交易所安全告警】**<br>电话与短信同步施压，引导受害者在手机端打开仅差一个字母的高仿单点登录域名（如 `fcc-okta[.]com`）。 |
| **2. 前置真实人机验证（反爬 + 增信）** | 打开钓鱼页后并不直接展示密码框，而是先调用**真实的第三方 `hCaptcha` 人机验证**——既彻底拦截自动化安全爬虫扫描，又利用用户「只有正规大厂页面才有验证码」的心理预期大幅增强可信度。 | **【前置真人核验诱导】**<br>要求先完成「Confirm you are human」hCaptcha 验证方可进入登录页。 |
| **3. 端内强迫交互** | 通过验证码后加载 1:1 像素级克隆的移动端 Okta SSO 或交易所密码框；受害者提交账号密码后，页面转入由后台攻击者实时操控的等待态，按需动态弹出短信 2FA、Push 推送审批提示、密码重置链接输入框乃至**手持身份证件照上传框**。 | — |
| **4. 盗刷/收割** | 后台操作员实时拿走明文密码、一次性验证码、密码重置 URL 与高清手持证件照，当场突破企业内网 SSO 或绕过加密货币交易所人工 KYC 审核清空数字资产。 | — |

### 汇聚信源与样本
* [Lookout Threat Intelligence: CryptoChameleon — New Phishing Tactics Exhibited in FCC & Crypto Attacks (2024-02-29)](https://www.lookout.com/threat-intelligence/article/cryptochameleon-fcc-phishing-kit)
* [PRODAFT GitHub IOC: LARVA-147 (CryptoChameleon) Threat Actor Tracking](https://github.com/prodaft/malware-ioc)
* [VMware Security Blog: Beware of CryptoChameleon Social Engineering Phishing Kit (2024-03-26)](https://blogs.vmware.com/euc/2024/03/beware-of-cryptochameleon-the-new-phishing-threat-that-uses-social-engineering-to-trick-victims.html)
