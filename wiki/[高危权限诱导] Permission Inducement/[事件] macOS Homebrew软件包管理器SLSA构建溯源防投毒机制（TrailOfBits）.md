# [事件] macOS Homebrew软件包管理器SLSA构建溯源防投毒机制（TrailOfBits）

> **所属分类**：`[高危权限诱导] Permission Inducement` ｜ **平台**：macOS ｜ **细分缺口**：M2/M3 macOS Homebrew 软件包管理器引入 SLSA 构建溯源防命令行投毒机制  
> **漏洞/事件标识**：`Trail of Bits — Adding SLSA Build Provenance to Homebrew` ｜ **公开日期**：2023-11-06 ｜ **采集批次**：`Hop 238B`（`v9.6.0`）

## 1. 核心机制与权限边界绕过分析
Trail of Bits 联合 OpenSSF 为 macOS 事实标准命令行包管理器 **Homebrew** 引入加密可验证的 SLSA Build L2 构建溯源证明：由于终端安装命令天然绕过浏览器下载隔离属性（`com.apple.quarantine`）且深受 macOS 开发者信任，黑产频繁借仿冒 Homebrew 站点或污染包源诱导执行恶意安装脚本；构建溯源机制使终端能够密码学核验包体确由官方 CI/CD 产出。

## 2. 界面诱骗与交互利用面（§0）
针对黑产高频仿冒 `brew install` 命令行安装指南诱骗 macOS 用户跳过 Gatekeeper 的供应链与社工风险提供验证基线。

## 3. 端侧行为序列
1. macOS 开发者通过终端执行软件包安装命令，常规路径不触发图形化 Gatekeeper 隔离校验。
2. 攻击者试图通过伪造安装命令或篡改上游构建产物向开发终端投递窃密载荷。
3. 启用 SLSA 构建溯源校验后，客户端在落盘前自动核验加密构建证明并拒绝来源不明包体。

## 4. 典型诱骗话术 / 弹窗主体伪造特征
> 黑产常以仿冒官方 Homebrew 一键安装指令（ClickFix 变体）诱骗用户在终端粘贴执行恶意脚本。

## 5. 四层协同防御矩阵（SCHEMA v2.3）
| 防御层 | 检测与拦截策略 |
| :--- | :--- |
| **SG（系统守卫）** | 保持 Homebrew 更新并强制开启包体构建溯源（attestation）校验，禁止盲目执行非官方域名的 `curl | bash` 安装脚本。 |
| **HSDR（端侧检测响应）** | 在 Endpoint Security 中监控终端执行伪装 Homebrew 安装命令却连接非官方域名的下载行为。 |
| **page-tagger（界面识别）** | 识别搜索广告中仿冒 `brew.sh` 官网并提供篡改一键安装命令的钓鱼页面。 |
| **3B Agent（端侧智能体）** | 当用户从未知网页复制含 `brew` 字样却指向陌生外部 URL 的终端命令时立即拦截警示。 |

## 6. 一手来源与溯源证据
- [Trail of Bits (2023-11-06) — Adding Build Provenance to Homebrew](https://blog.trailofbits.com/2023/11/06/adding-build-provenance-to-homebrew/)
