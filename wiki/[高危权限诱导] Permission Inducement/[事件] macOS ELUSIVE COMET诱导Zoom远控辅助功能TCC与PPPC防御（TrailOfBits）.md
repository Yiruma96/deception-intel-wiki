# [事件] macOS ELUSIVE COMET诱导Zoom远控辅助功能TCC与PPPC防御（TrailOfBits）

> **所属分类**：`[高危权限诱导] Permission Inducement` ｜ **平台**：macOS ｜ **细分缺口**：M1/M5 ELUSIVE COMET 社工诱导开启 Zoom 远程控制辅助功能 TCC 权限与 MDM PPPC 防御  
> **漏洞/事件标识**：`Trail of Bits — Mitigating ELUSIVE COMET Zoom Remote Control Attacks` ｜ **公开日期**：2025-04-17 ｜ **采集批次**：`Hop 238B`（`v9.6.0`）

## 1. 核心机制与权限边界绕过分析
Trail of Bits 针对朝鲜关联威胁组织 **ELUSIVE COMET** 利用虚假访谈/投资会议在 Zoom 通话中社工诱导受害者点击批准“远程控制（Remote Control）”并授予 Zoom macOS 辅助功能（Accessibility）TCC 权限以直接接管主机、投放窃密载荷的攻击链，提出企业级纵深防御方案：通过不可被普通用户移除的 MDM PPPC 配置描述文件锁定禁止 Zoom 辅助功能权限，并辅以定时 TCC 数据库监测与自动重置脚本。

## 2. 界面诱骗与交互利用面（§0）
在看似正常的 Zoom 视频会议中，攻击者借“演示产品/排查音频故障”话术诱导受害者在原生 Zoom 弹窗点击“批准远程控制”并在系统设置勾选辅助功能。

## 3. 端侧行为序列
1. 攻击者冒充媒体记者、投资人或合作伙伴邀请目标进入 Zoom 视频会议。
2. 会议中以协助调试或演示为由发起 Zoom 远程控制请求，诱导目标授予 Zoom 系统辅助功能 TCC 权限。
3. 攻击者随即远程接管受害者 macOS 桌面，快速打开终端或浏览器投放恶意窃密载荷并转移加密资产。

## 4. 典型诱骗话术 / 弹窗主体伪造特征
> “我这边帮您调试一下演示画面，请点一下屏幕上方允许远程控制并在系统隐私里勾选 Zoom 辅助功能。”

## 5. 四层协同防御矩阵（SCHEMA v2.3）
| 防御层 | 检测与拦截策略 |
| :--- | :--- |
| **SG（系统守卫）** | 企业通过 MDM 下发锁定版 PPPC 配置描述文件，专门吊销并禁止 Zoom 获取 `kTCCServiceAccessibility` 权限而不影响正常视频会议。 |
| **HSDR（端侧检测响应）** | 持续监测 TCC 数据库中会议软件新增辅助功能授权记录，以及 Zoom 进程在会议期间异常触发跨应用键鼠控制或终端启动。 |
| **page-tagger（界面识别）** | 在视频会议客户端弹出“请求远程控制您的屏幕”提示框时叠加高危防欺诈警示横幅。 |
| **3B Agent（端侧智能体）** | 检测到会议软件刚获批辅助功能权限后立即出现终端执行或钱包/密码管理器访问时强制中断远控会话。 |

## 6. 一手来源与溯源证据
- [Trail of Bits (2025-04-17) — Mitigating ELUSIVE COMET Zoom Remote Control Attacks](https://blog.trailofbits.com/2025/04/17/mitigating-elusive-comet-zoom-remote-control-attacks/)
