# [事件] macOS AMOS借搜索广告仿冒Parallels与Arc假安装器窃密（Cyble）

> **所属分类**：`[高危权限诱导] Permission Inducement` ｜ **平台**：macOS ｜ **细分缺口**：M2/M3/M4 AMOS 借搜索广告仿冒 Parallels/CleanMyMac/Arc/Pixelmator 假安装器  
> **漏洞/事件标识**：`Cyble — AMOS Malvertising & Cookie Restoration` ｜ **公开日期**：2024-01-25 ｜ **采集批次**：`Hop 233B`（`v9.3.5`）

## 1. 核心机制与权限边界绕过分析
Cyble 追踪 **Atomic macOS Stealer（AMOS）** 通过 Google 搜索广告大规模仿冒 Parallels Desktop、CleanMyMac、Arc Browser 与 Pixelmator 等高频 Mac 商业软件官网分发假安装器：诱导用户绕过 Gatekeeper 运行并套取系统密码后，窃取钥匙串、浏览器密码与 Cookie，且集成过期 Cookie 复活技术以长期劫持账号。

## 2. 界面诱骗与交互利用面（§0）
高仿知名付费/热门 Mac 工具官方下载页，叠加 DMG 安装引导与假密码框完成初始执行与凭据采集。

## 3. 端侧行为序列
1. 用户搜索热门 Mac 软件名称时误点排名前列的恶意搜索广告进入仿冒官网。
2. 下载并挂载假冒 DMG 安装器，按界面指引绕过 Gatekeeper 拦截并输入系统密码。
3. AMOS 静默窃取钥匙串、加密钱包与浏览器 Cookie 并利用令牌机制复活过期会话。

## 4. 典型诱骗话术 / 弹窗主体伪造特征
> 以“官方免费试用/高速下载 Mac 版客户端”搜索广告吸引下载，再以安装授权名义索取系统密码。

## 5. 四层协同防御矩阵（SCHEMA v2.3）
| 防御层 | 检测与拦截策略 |
| :--- | :--- |
| **SG（系统守卫）** | 结合浏览器反恶意广告过滤与 Gatekeeper 强公证校验，阻止右键强行打开未公证第三方安装包。 |
| **HSDR（端侧检测响应）** | 监控新挂载 DMG 内二进制调用 AppleScript 假密码框并批量打包浏览器配置与钥匙串文件。 |
| **page-tagger（界面识别）** | 识别搜索广告落地页中域名与官方品牌不符的高仿 Mac 软件下载界面。 |
| **3B Agent（端侧智能体）** | 检测到仿冒知名软件的未公证安装包请求系统密码或导出浏览器 Cookie 数据库时立即终止。 |

## 6. 一手来源与溯源证据
- [Cyble (2024-01-25) — Uncovering Atomic Stealer (AMOS) Strikes and Dead Cookies Restoration](https://cyble.com/blog/uncovering-atomic-stealer-amos-strikes-and-the-rise-of-dead-cookies-restoration/)
