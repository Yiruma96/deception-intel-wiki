# [事件] North Pole Security 剖析 macOS 文件访问授权防线（2026）：反制 AMOS 与 Sploitlight 插件及 Docker 无头挂载钥匙串链

- **追踪批次**：`Hop-180B`
- **涉及地区**：全球（macOS 企业与研发终端）
- **披露/更新时间**：2026-09-01
- **§0 准入自检**：符合 §0：系统剖析 AMOS 借假密码框配合直拷 `~/Library/Keychains/` 离线破解、Sploitlight（`CVE-2025-31199`）投递未签名 `.mdimporter` 绕过 TCC，以及篡改 Docker Desktop 无头挂载钥匙串三大端侧权限绕过链。

## 1. 机制与诱骗面综述

2026 年，North Pole Security 发布 macOS 文件访问授权（File Access Authorization, FAA）架构深度技术文档，援引 Jamf 2026 Security 360 报告指出窃密木马已占全部 Mac 恶意软件近三分之一，并直指 macOS 用户态缺乏进程级文件隔离的核心痛点——任意以当前用户身份运行的恶意程序均可直接读取浏览器与 Slack 会话 Cookie、`~/Library/Keychains/` 原始数据库、`~/.ssh/` 与 `~/.aws/` 云密钥。文档重点剖析了三大高危绕过手法：Atomic Stealer（AMOS）通过假密码框套取登录密码后直接拷贝原始 Keychain 文件离线解密；Sploitlight（`CVE-2025-31199`）向 `~/Library/Spotlight` 投递未签名 `.mdimporter` 插件绕过 TCC 窃取 Apple Intelligence 地理定位与人脸识别缓存；以及篡改 Docker Desktop 配置文件启用无头容器模式，免 UI 将钥匙串挂载为容器卷直接外传。

## 2. 端侧四阶段交互链

1. **入口落地（用户态窃密载体运行）**：受害者在钓鱼下载、ClickFix 或伪装工具诱导下运行恶意进程，载荷立即继承当前登录用户的全部用户态文件读取权限。
2. **绕过 API 与 TCC 约束（三条并行路径）**：AMOS 跳过 Keychain API 直接拷贝 `~/Library/Keychains/` 与 Chrome `Cookies` 文件并弹假密码框套取解密口令；Sploitlight 将未签名 `.mdimporter` 放入 `~/Library/Spotlight` 绕过 TCC；容器化窃密则篡改 Docker Desktop 配置开启无头模式。
3. **高敏凭据与 AI 隐私收割**：攻击者借此免交互掠夺绕过 MFA 的浏览器/Slack 会话 Cookie、SSH/AWS/Kube 生产密钥、Apple Intelligence 地理与人脸缓存，或通过 Docker 卷挂载无感导出钥匙串。
4. **基于进程白名单的 FAA 端侧阻断**：部署细粒度 File Access Authorization 规则，将上述高敏路径锁定为仅允许官方签名合法进程（如 Chrome、Slack、SecurityAgent）访问，彻底切断用户态横向窃密。

## 3. 核心要点提炼

- **macOS 同用户态“全透明互读”是窃密爆发的架构根因**：不突破 root、不触发 TCC 弹窗，恶意程序即可直接从磁盘拷走 Chrome Cookie、Slack 令牌与 `~/.ssh`/`~/.aws`/`~/.kube`。
- **Sploitlight（`CVE-2025-31199`）与 Docker 卷挂载开辟新型 TCC 旁路**：分别借助未签名 Spotlight 导入插件与合法开发者容器配置篡改绕过传统权限提示。
- **以进程归属绑定路径的 FAA 规则是治本之道**：不再信任“只要是当前用户进程就可读取”，从内核/ESF 层强制执行进程-路径最小权限访问控制。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（静态与图谱规则）**：将 `~/Library/Spotlight/*.mdimporter` 未签名插件写入、Docker Desktop 配置文件篡改及直接访问 `~/Library/Keychains/` 与 `~/.aws`/`~/.kube` 的第三方二进制纳入高危静态与配置审计规则。
- **HSDR（高危行为动态审计）**：基于 macOS ESF 部署 File Access Authorization（FAA）策略，仅允许对应官方签名进程访问浏览器 Cookie、Slack 令牌、Keychain 数据库与云密钥目录，实时阻断越权读取。
- **page-tagger（端侧界面意图分类）**：在前端拦截 AMOS/Banshee/Cthulhu 的 ClickFix 与假密码框弹窗，前置阻断离线破解钥匙串所需的登录口令泄露。
- **3B Agent（端侧多模态语义研判）**：综合非浏览器进程直读 Chrome Cookie、异常写入 Spotlight 插件或篡改 Docker 挂载配置的行为序列，自动判定为 macOS 窃密绕过并隔离处置。

## 5. 一手验证来源

- [File Access Authorization | Workshop - North Pole Security](https://northpole.security/features/file-access-authorization)
