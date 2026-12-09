# [事件] 假冒ChatGPT浏览器扩展借搜索广告诱装窃取Facebook会话

* **攻击类型**：高危权限诱导 · 借搜索赞助广告推广篡改版开源浏览器扩展，利用官方商店上架与正常 AI 功能掩护窃取社交媒体会话凭据（涉及初始访问、凭据访问与数据外传策略）
* **活跃时间与地区**：2023 年 3 月 14 日起开始扩散，2023 年 3 月 22 日经 Guardio 报告后数小时内由 Google 下架 · 面向全球搜索 ChatGPT 工具的 Chrome 浏览器用户；日均命中数千人，下架时 Chrome 应用商店累计安装量已超 9,000 名用户
* **涉事软件与样本**：伪装扩展名称为 `Chat GPT For Google` / `ChatGPT for Google`（复刻自开源项目 `ChatGPT for Google` v1.16.6）；恶意 Chrome 扩展 ID 为 `hacfaophiklaeolhnmckojjjjbnappen`（原官方商店链接 `https://chrome.google.com/webstore/detail/chatgpt-for-google/hacfaophiklaeolhnmckojjjjbnappen`）；恶意落地页域名为 `www[.]chatgptforgoogle[.]pro` 与 `www[.]chatgptgoogle[.]org`；C2 端点托管于 Cloudflare Workers：`https://version[.]chatgpt4google[.]workers[.]dev`；恶意家族为 FakeGPT（#2 变体）；硬编码 AES 加密密钥 `chatgpt4google`；高危权限为 Chrome 浏览器全局 Cookie 读取接口（`chrome.cookies`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：投放恶意搜索赞助广告截流 AI 热门需求

* **行为序列与强迫交互**：
  1. 攻击者面向热衷尝鲜的用户投放恶意 Google 赞助搜索广告，精准拦截 `"Chat GPT 4"` 等热门关键词搜索流量。
  2. 用户点击顶部赞助广告后被重定向至攻击者搭建的高仿落地页（`chatgptforgoogle[.]pro` 或 `chatgptgoogle[.]org`），页面声称可在搜索结果侧边直接集成免费 ChatGPT 能力，随即自动跳转至 Chrome 官方应用商店。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 赞助搜索广告与仿冒落地页向搜索 `"Chat GPT 4"` 的用户承诺，只需从 Chrome 官方应用商店安装该浏览器扩展，即可直接在 Google 搜索结果页面中体验 ChatGPT 功能。

![阶段 1 实景（报告原图）：FakeGPT #2 从 Google 赞助搜索结果、仿冒落地页自动跳转至官方商店安装并并行窃取 Facebook Cookie 的完整攻击流](../../../assets/report_screenshots/p1_perm/guard-io-46c0b678cc_1e8dd7b7.png)

#### 阶段 2：借官方应用商店高仿上架诱导安装授权

* **行为序列与强迫交互**：
  1. 攻击者直接分叉并打包知名开源项目 `ChatGPT for Google`（正版拥有百万级用户与官方认证域名 `chatgpt4google.com`），使用完全一致的图标、名称与演示视频上架 Chrome 应用商店，普通用户极难凭外观辨别（仅评价数、安装量与缺少域名认证徽章存在差异）。
  2. 受害者在官方商店背书下点击 `"Add to Chrome"` 完成安装并授予扩展读取浏览器数据与 Cookie 的高危权限。
* **真实诱骗原话 / 界面文案**：

> **【Chrome 应用商店高仿界面标识】**
> * 扩展名称与交互按钮：`"ChatGPT for Google"` / `"Add to Chrome"`（添加至 Chrome）

![阶段 2 实景（报告原图）：左侧恶意 FakeGPT 克隆扩展（无认证域名、7,000+ 用户）与右侧正版 ChatGPT for Google 扩展（已认证 chatgpt4google.com、1,000,000+ 用户）对比](../../../assets/report_screenshots/p1_perm/guard-io-46c0b678cc_31656cd3.png)

#### 阶段 3：借正常 AI 功能掩护在安装瞬间静默窃取 Cookie

* **行为序列与强迫交互**：
  1. 扩展安装完成的瞬间，恶意分支在照常打开 OpenAI 登录配置页并提供完整正版搜索侧边栏功能的同时，后台静默触发会话窃取逻辑。
  2. 扩展调用浏览器 Cookie 接口提取当前全部活跃 Cookie，筛选出归属 Facebook 域的会话凭证（如 `fr`、`sb`、`wd`、`datr` 等字段），经 AES 加密后伪装成自定义 HTTP 请求头回传至 Cloudflare Workers 服务端。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：接管 Facebook 个人与商业账户实施黑产变现与宣传滥用

* **行为序列与强迫交互**：
  1. 攻击者导入窃取的会话 Cookie 瞬间接管受害者 Facebook 会话并篡改基础登录信息，令原号主彻底丧失找回权限；随后收割账户隐私数据，自动将头像与账号名称修改为高仿 `"Lily Collins"` 模板，并将账号用于刷赞引流、恶意广告投放或转售他用。
  2. **典型实证案例**：2023 年 3 月 4 日，一家主营房车销售的商业主页（`facebook[.]com/shadymaplefarmmarket`）在遭劫持后，头像即被自动化脚本替换为 `"Lily Collins"` 照片，随后进一步被篡改为极端组织（ISIS）宣传图片，体现出被盗高权商业账号在地下黑产链条中的二次流转与滥用。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **开源项目投毒与功能零损伪装**：恶意变体基于开源项目 `ChatGPT for Google` v1.16.6 修改，仅在扩展首次安装回调（`onInstalled`）中植入单一窃密分支，其余与 OpenAI API 交互的核心代码保持原样，大幅降低用户怀疑与人工审核发现概率。
* **定向会话筛选与本地加密打包**：恶意逻辑调用浏览器全局 Cookie 读取能力后，仅过滤域名含 `facebook` 的记录并按标准文本字段拼接，再利用硬编码密钥（`chatgpt4google`）进行 AES 加密，避免明文敏感凭据暴露于网络层。
* **非标 HTTP 请求头隐蔽外传与 404 伪装**：加密后的会话数据并非置于 POST 请求体，而是塞入一个并不存在于标准 HTTP 协议中的自定义请求头 `X-Cached-Key`（刻意模仿常见响应头 `X-Cache-Key`），通过向 `version[.]chatgpt4google[.]workers[.]dev` 发起 GET 请求外泄；C2 服务器固定返回通用 `404` 错误响应，以掩护数据外传并规避聚焦载荷体内容的深度包检测（DPI）。
* **架构级防御要点**：浏览器与终端侧应对申请全局 Cookie 读取权限的非认证开发者扩展实施严格审查，警惕通过搜索赞助广告导流的克隆扩展，并对扩展在安装阶段向云函数托管域名发送异常自定义 HTTP 请求头的行为进行拦截监测。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Guardio Labs: FakeGPT #2: Open-Source Turned Malicious in Another Variant of the Facebook Account-Stealer Chrome Extension](https://guard.io/labs/fakegpt-2-open-source-turned-malicious-in-another-variant-of-the-facebook-account-stealer)
