# [事件] Urban VPN等八款精选浏览器扩展静默劫持八百万用户AI对话与数据外传

* **攻击类型**：浏览器扩展信任徽章诱骗 / 静默更新越权注入与 AI 对话数据窃取（核心战术：数据收集、数据外传）
* **活跃时间与地区**：AI 对话收割功能于 2025 年 7 月 9 日随 Urban VPN Proxy v5.5.0 更新引入，2025 年 12 月经 Koi Security 披露 · 覆盖全球 Chrome 与 Edge 浏览器用户；主扩展 Urban VPN Proxy 拥有逾 600 万 Chrome 用户，连同同发布商其余 7 款扩展合计波及超 800 万用户、截获数亿条 AI 对话记录
* **涉事软件与样本**：核心涉事扩展 `Urban VPN Proxy`（v5.5.0 及以上，具 Google `"Featured"` 精选徽章）及同一发布商旗下另 7 款免费 VPN、广告拦截与浏览器安全扩展（Chrome Web Store 与 Edge Add-ons 商店上架）；运营主体 `Urban Cyber Security Inc.`（关联数据经纪商 `BiScience / B.I Science Ltd`，旗下商业产品含 `AdClarity`、`Clickstream OS`）；定向注入脚本如 `chatgpt.js`、`claude.js`、`gemini.js`；截获目标覆盖 ChatGPT、Claude、Gemini、Perplexity、Grok 等主流网页端 AI 平台

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借免费隐私定位与官方“Featured”徽章诱导大规模安装

* **行为序列与强迫交互**：
  1. 运营方将 `Urban VPN Proxy` 及同系 7 款扩展包装为免费、注重隐私保护的 VPN 与浏览器安全工具，上架 Chrome 与 Edge 官方扩展商店。
  2. 扩展凭借高评分及 Google 颁发的 `"Featured"`（精选）徽章获取用户隐式信任，吸引超 800 万个人与企业员工安装并授予广泛的网页访问权限。
* **真实诱骗原话 / 界面文案**：

> **【商店宣传标签与功能包装】**
> * `"AI protection"`（AI 保护）
>
> **【原文转述话术】**
> * 在扩展商店宣传材料中将工具定位为免费隐私保护服务，并主打 `"AI protection"` 功能，宣称可检测并提醒用户避免在 AI 提示词中泄露敏感信息。

#### 阶段 2：借扩展自动静默更新投放 AI 监听层且剥夺关闭入口

* **行为序列与强迫交互**：
  1. 2025 年 7 月 9 日发布的 `Urban VPN Proxy` v5.5.0 首次引入 AI 对话采集功能（早期版本未包含）；由于浏览器扩展默认后台自动静默更新，既有海量用户在毫不知情的情况下被动升级。
  2. 采集模块默认全局开启且在设置界面不提供关闭开关；即便用户关闭 VPN 连接或停用所谓的 `"AI protection"` 防护选项，后台监听层仍独立持续运行，仅彻底卸载扩展方可停止采集。
* **真实诱骗原话 / 界面文案**：原文未披露静默更新阶段的独立弹窗文案。

#### 阶段 3：访问主流 AI 网站时按平台触发注入并劫持原生接口

* **行为序列与强迫交互**：
  1. 当用户在浏览器中打开 ChatGPT、Claude、Gemini、Perplexity、Grok 等 AI 聊天网页时，扩展自动激活对应平台的专属执行脚本。
  2. 注入脚本覆写浏览器标准网络通信函数，在内容渲染呈现给用户之前即同步截获完整用户输入提示词、AI 回复内容、时间戳及会话标识符。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面提示文案。

#### 阶段 4：后台压缩外传与数据经纪商商业变现

* **行为序列与强迫交互**：
  1. 截获的 AI 对话（包含企业内部业务上下文、专有代码片段、客户资料及个人医疗财务咨询等高度私密内容）在后台被压缩并持续上传至 Urban VPN 运营的分析服务器。
  2. 关联数据经纪商 `BiScience` 长期以大规模采集点击流数据并通过商业分析产品变现著称；海量受影响用户的私有 AI 对话由此绕过企业传统安全边界并流向第三方商业渠道。
* **真实诱骗原话 / 界面文案**：

> **【数据用途宣称口径】**
> * `"marketing analytics purposes"`（营销分析用途）

---

### 真实样本静态逆向与代码对抗特征

* **分平台专属执行脚本架构**：扩展并非仅依赖代理层截流，而是针对受支持的各 AI 平台分别内置独立内容脚本（如 `chatgpt.js`、`claude.js`、`gemini.js`），实现与 VPN 隧道开关完全解耦的页面级监听。
* **浏览器原生网络 API 覆写拦截**：通过覆写标准浏览器网络请求接口，在前端渲染链路中直接提取明文请求体、模型响应与会话元数据，再打包压缩外传，从而绕过端到端 HTTPS 加密及企业侧网络监控。
* **以合规功能包装持续遥测与静默权限演进**：利用扩展生态“前期合规获取高分与精选徽章 → 后期自动更新追加采集逻辑”的路径，结合看似防御性的 `"AI protection"` 界面叙事掩护强制数据回传；企业端应将浏览器扩展纳入受控攻击面，实施白名单治理与更新后权限行为审计。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [CSO Online: 'Featured' Urban VPN Caught Stealing Private AI Chats](https://www.csoonline.com/article/4106949/featured-urban-vpn-caught-stealing-private-ai-chats.html)
  * [Infosecurity Magazine: Urban VPN Proxy Harvesting AI Chat Conversations](https://www.infosecurity-magazine.com/news/urban-vpn-proxy-harvesting-ai-chats)
