# [事件] macOS Fleet托管端Homebrew Cask元数据命令注入提权Root（VulnCheck）

> **所属分类**：`[高危权限诱导] Permission Inducement` ｜ **平台**：macOS ｜ **细分缺口**：M2/M5 Fleet MDM 托管端 Homebrew Cask 元数据命令注入提权 Root  
> **漏洞/事件标识**：`VulnCheck — Fleet MDM Homebrew Cask Root Command Injection` ｜ **公开日期**：2026-09-26 ｜ **采集批次**：`Hop 232B`（`v9.3.0`）

## 1. 核心机制与权限边界绕过分析
VulnCheck 披露开源企业端点与 MDM 管理平台 **Fleet**（`< v4.92.0`）在为托管 macOS 主机生成 Homebrew Cask 安装/卸载脚本时存在元数据转义遗漏：未转义的外部软件元数据可携入 Shell 命令替换语义，在托管主机执行企业软件下发安装或卸载时以 Root 权限执行任意命令。

## 2. 界面诱骗与交互利用面（§0）
依托企业 IT 管理员通过 MDM 自助商店下发或卸载正规软件的受信任流程触发，终端用户无需输入密码且完全信任企业托管安装弹窗。

## 3. 端侧行为序列
1. 上游软件源元数据被植入未经转义的命令替换字符并进入旧版自动化清单生成流程。
2. 企业 macOS 终端通过 MDM 自助安装或卸载对应托管软件，触发以 Root 权限运行的安装脚本。
3. 脚本解释执行注入内容，在受管主机上无额外密码提示即获得 Root 级代码执行权限。

## 4. 典型诱骗话术 / 弹窗主体伪造特征
> 借企业 MDM 托管软件商店的官方安装/卸载流程静默触发，用户与管理员界面均呈常规部署状态。

## 5. 四层协同防御矩阵（SCHEMA v2.3）
| 防御层 | 检测与拦截策略 |
| :--- | :--- |
| **SG（系统守卫）** | 升级 Fleet 至 `v4.92.0+` 并强制对所有上游软件元数据执行全量安全转义与脚本静态安全审计。 |
| **HSDR（端侧检测响应）** | 监控企业 MDM 代理执行安装/卸载脚本时派生非预期外部下载命令或异常系统配置修改。 |
| **page-tagger（界面识别）** | 对企业自助软件安装门户与第三方包管理器来源信誉进行持续核验与变更审计。 |
| **3B Agent（端侧智能体）** | 发现 MDM 软件安装脚本在运行期执行与安装包解包无关的异常 Shell 外连或持久化动作时立即阻断。 |

## 6. 一手来源与溯源证据
- [VulnCheck (2026-09-26) — Fleet Homebrew Cask OS Command Injection via Metadata on Managed macOS Hosts](https://www.vulncheck.com/advisories/fleet-homebrew-cask-os-command-injection-via-metadata)
