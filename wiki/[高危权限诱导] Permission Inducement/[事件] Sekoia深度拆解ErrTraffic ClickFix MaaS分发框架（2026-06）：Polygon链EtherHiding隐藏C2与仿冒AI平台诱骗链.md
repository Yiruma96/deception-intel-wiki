# Sekoia深度拆解ErrTraffic ClickFix MaaS分发框架（2026-06）：Polygon链EtherHiding隐藏C2与仿冒AI平台诱骗链

- **追踪批次**：`Hop-193B`（macOS 高危权限诱导专项）
- **涉及地区**：全球
- **披露/更新时间**：2026-06-16
- **§0 准入自检**：具备完整App/界面诱骗环节（ErrTraffic作为商业化ClickFix MaaS分发框架，被注入遭入侵WordPress站点及仿冒Google Antigravity、ChatGPT等AI开发者平台钓鱼站，按访问者OS精准投递ClickFix交互诱饵与对应macOS/Windows窃密载荷），具备四阶段交互链与端侧防御落地。

## 1. 机制与诱骗面综述

Sekoia Threat Detection & Research（TDR）团队于2026年6月深度剖析了商业化ClickFix分发框架`ErrTraffic`（最早于2025年末曝光）。`ErrTraffic`以恶意软件即服务（MaaS）模式售卖，集成流量分发系统（TDS）能力，常被注入遭入侵的WordPress站点，同时在独立活动中搭建仿冒Google Antigravity、ChatGPT等热门AI平台的钓鱼网站精准面向开发者群体。框架全面采用EtherHiding技术将C2基础设施隐匿于Polygon区块链智能合约中作为Dead Drop Resolver（DDR）；TDR识别出`Analytics`与`Beer`两大独立运营集群，其中`Beer`支持多租户各自绑定独立合约与跨端窃密载荷（涵盖macOS与Windows）。

## 2. 端侧四阶段交互链

1. **遭入侵WordPress与仿冒AI平台双路引流**：受害者访问被注入`ErrTraffic` JS脚本的WordPress网站，或搜索误入仿冒Google Antigravity、ChatGPT的AI工具钓鱼站。
2. **Polygon智能合约EtherHiding解析配置**：注入脚本以EtherHiding机制向Polygon链上智能合约查询当前活跃的ClickFix落地页与载荷C2配置，规避传统域名封禁。
3. **TDS识别OS并弹出定制ClickFix交互页**：流量分发系统根据浏览器指纹识别macOS或Windows系统，渲染高仿人机验证或AI工具安装修复弹窗诱导复制命令至终端执行。
4. **多租户按OS下发窃密与远控载荷**：用户手动在终端执行命令后，绕过系统下载隔离与Gatekeeper，按租户配置拉取对应平台的窃密木马窃取开发凭证与加密资产。

## 3. 核心要点提炼

- 揭示ClickFix生态底层基础设施高度工业化：`ErrTraffic`将TDS分流、Polygon链上EtherHiding抗封禁与多租户MaaS打包为开箱即用套件。
- 仿冒Google Antigravity、ChatGPT等AI开发平台成为2026年定向打击macOS与跨端开发者的核心高转化诱饵。
- 仅靠域名黑名单已无法跟上区块链合约轮换速度，必须在端侧拦截“浏览器剪贴板 -> 终端自执行”行为链。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（安全卫士/安装管控）**：在浏览器安全网关层拦截常见WordPress被黑注入模式及仿冒AI开发者平台域名，强化macOS Terminal/Script Editor外链执行拦截。
- **HSDR（端侧行为检测）**：监控浏览器进程频繁请求Polygon/BSC公共RPC节点随后写入剪贴板Shell下载命令，并在短时间内由Terminal触发执行的关联链。
- **page-tagger（界面语义识别）**：识别仿冒ChatGPT、Antigravity等AI平台页面中要求“复制命令到终端完成环境初始化/人机验证”的ClickFix界面特征。
- **3B Agent（端侧智能决策）**：当开发者在macOS终端粘贴来源为未知网页且含远程脚本管道的命令时，实时拦截并提示`ErrTraffic`类ClickFix骗局风险。

## 5. 一手验证来源

- [Unveiling ErrTraffic: inside a growing ClickFix malware distribution framework - Sekoia](https://blog.sekoia.io/unveiling-errtraffic-inside-a-growing-clickfix-malware-distribution-framework)
