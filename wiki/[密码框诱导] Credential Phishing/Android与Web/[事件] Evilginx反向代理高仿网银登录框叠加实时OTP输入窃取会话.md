# [事件] Axios HTTP 客户端配合 Evilginx 等 AiTM 反向代理窃取 Microsoft 365 凭据与会话令牌

* **攻击类型**：密码框诱导（AiTM 中间人反向代理钓鱼与 HTTP 客户端自动化账号接管 ATO）
* **活跃时间与地区**：2018 年 2 月—2024 年 12 月（2025 年 1 月 30 日披露；其中 Axios 混合 AiTM 活动集中于 2024 年 6 月—11 月，Node Fetch 密码喷洒集中于 2024 年 6 月 9 日—12 月，Go Resty 集中于 2024 年 8 月—10 月） · 全球企业、金融机构与教育机构（2024 年下半年 78% 的 Microsoft 365 租户至少遭遇过一次基于特定 HTTP 客户端的 ATO 尝试，较前半年增长 7%；Axios 精准 AiTM 活动波及超 51% 的目标组织、攻陷 43% 的目标用户账号、月均成功率 38%，日均针对 20 名用户并于 2024 年 6 月 4 日达到单日 175 名峰值；并发的 Node Fetch 活动累计发起超 1,300 万次登录尝试、日均超 66,000 次、波及 3,000 余家组织逾 178,000 个账号，仅攻陷 2% 的目标组织）
* **涉事软件与样本**：目标平台为 Microsoft 365 与 Microsoft Office 登录应用；涉事 AiTM 工具为 `Evilginx` 反向代理平台、Axios HTTP 客户端（User-Agent：`axios/0.21.1`、`axios/0.21.4`、`axios/1.4.0`、`axios/1.6.5`、`axios/1.6.8`、`axios/1.7.2`、`axios/1.7.3`、`axios/1.7.4`、`axios/1.7.5`）及关联云恶意资产 `VodkaNimbus`；关联用户枚举与密码喷洒客户端包括 `okhttp/3.2.0`、`okhttp/3.14.7`、`okhttp/3.14.9`、`okhttp/4.9.3`、`okhttp/4.11.0`、`okhttp/4.12.0`、`python-requests/2.20.0`–`2.32.3`、`Go-http-client/1.1`、`Go-http-client/2.0`、`node-fetch` / `node-fetch/1.0 (+https://github.com/bitinn/node-fetch)`、`go-resty/2.14.0 (https://github.com/go-resty/resty)`；Axios 活动关联数据中心托管商 `Namecheap Inc.`、`LLC Internet Tehnologii`、`LLC Baxet`、`Global Internet Solutions LLC`、`MT6 LLC`（早期使用多处美国代理服务，后期全面转向俄罗斯代理），Node Fetch 关联托管商 `Hurricane Electric LLC`、`Black Mesa Corporation`、`M247 Europe SRL`；恶意 OAuth 应用回调 URL 包括 `https://nc.667af91ca5068[.]digital/auth`、`https://c.65a9b4549d87a[.]digital/auth` 与 `https://www.https-65a916cbc80e5[.]org/auth`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：精准选标与工作时段邮件引流

* **行为序列与强迫交互**：
  1. 在大规模自动化阶段前，部分长期攻击活动先基于历史泄露数据（如 2016 年 LinkedIn 凭据泄露库）通过 `OkHttp` 客户端进行用户枚举，筛选有效的企业邮箱地址，随后结合鱼叉式钓鱼与密码喷洒投递诱饵；同步还存在借助数百万被劫持住宅 IP 发起的 `python-requests`、`Node Fetch` 与 `Go Resty` 大规模密码喷洒背景流量（主要瞄准教育行业学生账号，平均每个目标账号承受约 1.8 次未授权登录尝试）。
  2. 在高成功率的混合 AiTM 攻击活动中，攻击者优先锁定掌握敏感数据或财务资源的高价值角色——覆盖交通运输、建筑、金融、IT 与医疗行业的企业高管、财务负责人、客户经理及运营人员。
  3. 攻击者按照工作日正常办公时间表投递携带反向代理链接的钓鱼邮件，日均精准投向 20 名目标用户（2024 年 6 月 4 日单日峰值达 175 名）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 1 实景（报告原图）：2024 年 1 月—12 月各类 HTTP 客户端用于账号接管（ATO）攻击的受影响用户账号数量月度趋势图](../../assets/report_screenshots/p2_cred/www-proofpoint-com-80981b6bab_850f5894.png)

#### 阶段 2：Evilginx 反向代理登录框呈现与实时 MFA/OTP 凭据截获

* **行为序列与强迫交互**：
  1. 受害者点击钓鱼邮件中的链接后，进入由 `Evilginx` 等 AiTM 反向代理平台承载的 Microsoft 365 登录页面，页面实时代理并呈现与目标组织一致的官方登录界面。
  2. 受害者在登录框中依次提交账号与密码后，反向代理将其转发至真实认证端并拉回动态 MFA 验证界面（如实时 OTP 验证码输入提示），诱导受害者完成多因素认证输入。
  3. 攻击者将负责流量拦截、请求改写与取消控制的 `Axios`（Node.js 与浏览器端 Promise HTTP 客户端）与 `Evilginx` 等 AiTM 平台结合，在单次认证流中同步截获用户明文凭据、实时 MFA 令牌及登录成功后签发的有效会话令牌，从而绕过多因素认证防护（Axios 混合 AiTM 方案月均账号攻陷成功率达 38%，2024 年 6 月至 11 月累计攻陷 43% 的目标用户账号）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（报告原图）：2024 年 1 月—12 月不同 HTTP 客户端在账号接管（ATO）攻击中的成功率对比，Axios 组合 AiTM 显著高于暴力破解类客户端](../../assets/report_screenshots/p2_cred/www-proofpoint-com-80981b6bab_a79b613d.png)

#### 阶段 3：Axios 客户端携带截获令牌登录并设置邮箱隐匿规则

* **行为序列与强迫交互**：
  1. 攻击者通过 `Namecheap Inc.`、`LLC Internet Tehnologii`、`LLC Baxet`、`Global Internet Solutions LLC`、`MT6 LLC` 等基础设施及俄罗斯代理节点，使用 `Axios` HTTP 客户端直接携带窃得的凭据与截获的 MFA/会话令牌访问特定的 Microsoft Office 登录应用，完成账号接管。
  2. 接管账户后，攻击者立即在受害者邮箱中创建新的收件箱规则，用于隐藏后续未授权操作痕迹、自动删除安全告警与往来证据、转出敏感邮件并配合实施后续金融/商业欺诈。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：敏感数据外泄与高权限 OAuth 恶意应用持久化

* **行为序列与强迫交互**：
  1. 攻击者遍历并窃取受损 Microsoft 365 租户内的敏感文档与业务数据，篡改文件及目录访问权限，并生成外部可访问的安全共享链接，以便后续持续未授权访问。
  2. 在部分入侵事件中，攻击者在受害租户内注册新的恶意 OAuth 应用程序，为其授予完整邮件读取与离线访问（full mail access and offline access）等过度权限范围，并将回调地址指向 `https://nc.667af91ca5068[.]digital/auth`、`https://c.65a9b4549d87a[.]digital/auth` 或 `https://www.https-65a916cbc80e5[.]org/auth`，即使受害者修改密码仍可保持对云端敏感资源的持久化控制（其云端恶意应用特征与 `VodkaNimbus` 活动存在关联）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Proofpoint: HTTP Client Tools Exploitation for ATO Attacks](https://www.proofpoint.com/us/blog/threat-insight/http-client-tools-exploitation-account-takeover-attacks)
