# [APT] ViperRAT伪装聊天与娱乐应用上架商店诱授权限实施中东定向窃密

* **攻击类型**：社交工程美人计诱骗（Honey-trap Social Engineering）＋官方应用商店（Google Play）合规伪装投毒＋全功能聊天应用掩护与二阶段监控载荷分级投递
* **活跃时间与地区**：
  * **时间线**：2017 年初（Lookout 首次披露 ViperRAT 针对以色列国防军 IDF 人员发起第三方聊天应用社交工程定向间谍活动）→ 2017 年大部分时间（受早期媒体曝光及关联域名/IoC 公开影响，活动一度趋于零星）→ 2018 年 4 月 16 日（Lookout 披露在 Google Play 官方商店捕获 2 款 ViperRAT 伪装聊天应用，经通报后已由 Google 下架）。
  * **地区与定量指标**：主要针对**中东地区**（2017 年早期明确锁定以色列国防军 IDF 人员；2018 年 Google Play 变体则疑似转向**沙特阿拉伯**或更广泛的中东地区目标）。2018 年发现的 2 款 Google Play 伪装聊天应用累计下载量**超过 1,000 次**（其中 `VokaChat` 下载量 **500–1,000 次**，`Chattak` 下载量 **50–100 次**）；2017 年早期调查中共识别出 **9 个** 二阶段全功能监控载荷应用。
* **涉事软件与样本**：
  * **恶意家族与归属**：移动高级持续性威胁（mAPT）家族 `ViperRAT`。
  * **Google Play 上架伪装应用（2 款，2018 年发现并已下架）**：
    * `VokaChat`（开发商显示 `Voka Ltd`，分类 `Communication`，分级 `Everyone`）：下载量 500–1,000 次；内嵌完整聊天功能与开发者隐私政策声明，关联 Firebase 项目 `https://console.firebase.google.com/project/vokachat/`。
    * `Chattak`（评级 `Mature 17+`）：下载量 50–100 次；同样实现完整聊天功能及隐私声明。
  * **C2 与关联基础设施域名**：`vokachat.website`、`chatackapp.coms`（原文拼写如此）、`weetdroids.com`。
  * **样本 SHA-1 哈希（Lookout 披露 5 个）**：
    * `b2f720c52588459cb270ac793bd4d159cd86f171`
    * `0f87d079df4fceb763f2671db34c6a3eedeb5ee1`
    * `d5cd496c9832289f111afbb475ccd7a09d7d3d3c`
    * `320f48b39320b3b2467771ac37cbc3bc88dc8c9b`
    * `780b19ecd13b954d16bb1ff2975e04900ad621d7`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假冒年轻女性社交搭讪与信任建立

* **行为序列与强迫交互**：
  1. 在 2017 年早期针对以色列国防军（IDF）的攻击波次中，攻击者冒充富有吸引力的年轻女性，在社交平台主动接近目标军人并建立亲密互动信任。
  2. 待信任建立后，攻击者向目标发送下载链接，劝说受害者点击链接安装其指定的第三方“私密聊天应用”以继续聊天；在 2018 年新版行动中，攻击者则借助官方商店与虚假在线用户形象（如 `VokaChat` 列表中的 `fabolamanso`、`Tom` 等）继续通过社交工程引导受害者下载。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者冒充年轻女性通过社交工程与目标搭讪并建立信任，随后向受害者发送链接并极力劝说其点击下载安装指定的定制聊天应用。

#### 阶段 2：借 Google Play 官方公信力消除防备并绕过侧载限制

* **行为序列与强迫交互**：
  1. **2017 年早期阶段（第三方侧载）**：受害者需根据攻击者指引，在手机系统设置中手动放行“允许安装第三方来源应用”，再点击链接完成木马化聊天应用安装。
  2. **2018 年升级阶段（Google Play 上架伪装）**：攻击者直接将 `VokaChat` 与 `Chattak` 两款定制聊天应用提交至 Google Play 官方应用商店，不仅补全了 Google 要求的开发者隐私政策声明，还完整实现了可正常收发消息的真实聊天功能以通过商店审查并消除目标疑虑。受害者看到应用位于 Google Play 官方商店后几乎不加怀疑即可一键点击 `Install` 安装，无需再开启第三方未知来源安装权限。
* **真实诱骗原话 / 界面文案**：

> **【Google Play 商店展示与伪装界面文本（VokaChat）】**
> * 应用名称与分类：`"VokaChat"` / `"Voka Ltd"` / `"Communication"` / `"Everyone"` / `"Install"`（安装）

![阶段 2 实景（报告原图）：Google Play 商店中上架的 ViperRAT 伪装应用 VokaChat 详情页及其内含登录、注册和用户列表界面截图](../../../../assets/report_screenshots/p1_perm/www-lookout-com-6804f0701e_3541fa4c.png)

#### 阶段 3：真实聊天界面掩护下的账号注册与设备画像测绘

* **行为序列与强迫交互**：
  1. 受害者打开 `VokaChat` 或 `Chattak` 后，应用展示规范的 `LOGIN` 与 `REGISTER` 界面，引导用户输入邮箱（`Email`）与密码（`Password` / `Repeat Password`）并点击 `GO` 注册账号。
  2. 应用未对输入邮箱的真实性或所有权做任何验证（允许填写虚假或他人邮箱），且据 Lookout 分析 `Chattak` 服务端在用户完成正确注册后会向客户端返回疑似包含虚假账号在内的其他用户列表信息（如 `VokaChat` 界面截图显示 `fabolamanso`、`Tom`）。
  3. 与此同时，ViperRAT 在后台静默收集并评估受陷设备的基础配置信息（Device profiling），以甄别目标价值与运行环境。
* **真实诱骗原话 / 界面文案**：

> **【应用内登录与注册界面文案（VokaChat）】**
> * 登录页：`"LOGIN"` / `"Email"` / `"Password"` / `"GO"` / `"Forgot your password ?"`（忘记密码？）
> * 注册页：`"REGISTER"` / `"Email"` / `"Password"` / `"Repeat Password"` / `"GO"`

#### 阶段 4：条件触发二阶段监控组件投递与持续远控窃密

* **行为序列与强迫交互**：
  1. **早期版本两阶段释放**：当早期木马化聊天应用完成设备画像并确认符合攻击者预设条件后，应用在后台尝试下载并安装功能远更全面的二阶段监控组件（Lookout 共捕获 9 个不同的二阶段监控载荷应用）。
  2. **长期控制与 C2 通信**：二阶段监控组件与 2018 年新版 `VokaChat`/`Chattak` 分别通过活跃的 C2 域名（`vokachat.website`、`chatackapp.coms`、`weetdroids.com`）及 Google Firebase 项目（`vokachat`）维持持久化远程通信，赋予攻击者对受陷移动设备的高度控制权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [mAPT ViperRAT Found in Google Play - Lookout](https://www.lookout.com/threat-intelligence/article/viperrat-google-play)
