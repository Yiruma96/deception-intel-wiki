# [事件] macOS Cheana Stealer假WarpVPN站点与自绘密码框窃取钥匙串（Cyble）

> **所属分类**：`[高危权限诱导] Permission Inducement` ｜ **平台**：macOS ｜ **细分缺口**：M2/M4 Cheana Stealer 假 WarpVPN 钓鱼站与自绘密码框窃取钥匙串  
> **漏洞/事件标识**：`Cyble — Cheana Stealer (Fake WarpVPN Campaign)` ｜ **公开日期**：2024-08-22 ｜ **采集批次**：`Hop 233B`（`v9.3.5`）

## 1. 核心机制与权限边界绕过分析
Cyble 披露跨平台 **Cheana Stealer** 窃密行动：攻击者长期运营拥有 5.4 万订阅者的 Telegram 频道建立信任，后将简介链接导向仿冒 VPN 客户端的钓鱼下载站；其 macOS 载荷运行后通过伪造图形界面弹窗套取系统密码，随后批量窃取钥匙串、SSH 密钥、浏览器 Cookie 与加密钱包数据。

## 2. 界面诱骗与交互利用面（§0）
依托前期提供正常服务积累的频道口碑引流下载假 VPN 客户端，并在安装配置环节弹出假系统密码框降低用户防备。

## 3. 端侧行为序列
1. 用户从长期运营的社群频道点击链接访问假冒 VPN 官网并下载 macOS 安装包。
2. 运行后弹出伪造消息与系统密码输入框诱导用户输入 macOS 登录密码。
3. 恶意程序借窃得凭据读取钥匙串、浏览器凭据、SSH 密钥与钱包资产并经 HTTPS 外传。

## 4. 典型诱骗话术 / 弹窗主体伪造特征
> 以“升级最新加密 VPN 客户端需验证系统管理员密码”诱导输入登录密码并放行安装。

## 5. 四层协同防御矩阵（SCHEMA v2.3）
| 防御层 | 检测与拦截策略 |
| :--- | :--- |
| **SG（系统守卫）** | 强制校验 VPN 客户端官方开发者公证签名，拦截非官方渠道分发且主动弹窗索取系统密码的未验证安装包。 |
| **HSDR（端侧检测响应）** | 监控非官方 VPN 二进制弹出异常 GUI 密码输入交互并随即批量读取钥匙串与 `~/.ssh` 目录。 |
| **page-tagger（界面识别）** | 识别由社交频道引流至非官方域名分发多平台 VPN 安装包的钓鱼落地页。 |
| **3B Agent（端侧智能体）** | 发现新下载的非公证 VPN 工具主动索取系统密码并尝试导出钥匙串时立即阻断。 |

## 6. 一手来源与溯源证据
- [Cyble (2024-08-22) — New Cheana Stealer Targets VPN Users Across Multiple Operating Systems](https://cyble.com/blog/new-cheana-stealer-targets-vpn-user/)
