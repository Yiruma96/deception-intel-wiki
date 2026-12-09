# [sample] macOS GoPhoto 合法签名滥用与 Genieo 浏览器劫持安装器样本（a4d8367d）

* **攻击类型**：合法开发者签名滥用 · 伪装安装向导与浏览器配置劫持
* **活跃时间与地区**：公开样本档案未披露具体活跃时间、目标地域、感染规模与涉案损失
* **涉事软件与样本**：伪装安装器 `GoPhoto`（478,448 字节 Mach-O Universal Fat，签名标识 `niv.Gophoto-it-Installer`） · 开发者签名证书 `Developer ID Application: Cool Mirage Ltd. (DU386F5V4G)` · 恶意/PUP 家族 `GoPhoto-Genieo` · 关联遥测与协议域名 `data[.]downloadstarter[.]net`、`www[.]genieo[.]com` · 载荷 SHA-256：`a4d8367dc2df3a8539b9baf8ee48d09f5a8e9f9d2d58431909de0bb0816464a0` · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/GoPhoto-Genieo_a4d8367dc2df_GoPhoto.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/GoPhoto-Genieo_a4d8367dc2df3a85.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以照片工具名义分发捆绑安装器

* **行为序列与强迫交互**：
  1. 攻击者将关联 `Genieo` 广告及流量劫持体系的安装器包装为 `GoPhoto` 安装程序进行分发，利用照片工具的正常软件外观吸引用户运行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：滥用有效 Apple Developer ID 签名获取系统放行

* **行为序列与强迫交互**：
  1. 样本持有由 `Cool Mirage Ltd. (DU386F5V4G)` 签发的有效苹果开发者证书及完整 OCSP/CRL 校验链，直接凭借合法签名获取 Gatekeeper 信任放行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：模态安装向导诱导用户确认继续安装

* **行为序列与强迫交互**：
  1. 安装器运行后调用原生 `NSAlert` 弹出模态交互向导，提供「继续安装」与「跳过安装」双操作分支，诱导用户按常规装机习惯确认继续。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 安装向导通过原生模态对话框提供「继续安装」与「跳过安装」操作按钮，并关联 Genieo 协议与隐私条款链接（具体说明正文未在静态字符表中保留）。

#### 阶段 4：篡改主流浏览器扩展配置并回传安装遥测

* **行为序列与强迫交互**：
  1. 用户点击继续后，程序依次触发 Safari、Chrome 与 Firefox 扩展安装逻辑，修改浏览器扩展及配置目录以实现默认搜索与主页劫持。
  2. 同时向 `data[.]downloadstarter[.]net` 回传安装标识与环境统计数据；程序虽含钥匙串持久化相关方法命名，但未检出明确的硬件钱包窃取证据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **合法签名信任滥用**：样本为 Mach-O Universal Fat 可执行体（478,448 字节），携带完整非临时开发者签名 `Developer ID Application: Cool Mirage Ltd. (DU386F5V4G)` 与 Apple 证书校验端点，说明单纯依赖证书有效性校验无法阻断灰色或恶意捆绑安装器。
* **交互与静态分析边界**：Objective-C 接口清晰呈现 `NSAlert` 模态向导（`continueInstallation:` / `skipInstallation:`）及三类浏览器扩展部署方法，并结合 `NSWorkspace` 与系统执行接口落盘配置；尽管明文出现钥匙串持久化相关 selector 命名，但深层符号未直接导入 `Security` 框架且缺乏弹窗逐字文案，完整凭据交互与界面文字需结合动态运行补充核验。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇由原样本归档记录整理；样本内含关联协议链接 `hxxp://www[.]genieo[.]com/eula/` 与 `hxxp://www[.]genieo[.]com/privacypolicy/`）
* **真实下载样本**：
  * 来源池：`ObjectiveSee_Local` · SHA-256：`a4d8367dc2df3a8539b9baf8ee48d09f5a8e9f9d2d58431909de0bb0816464a0`
  * 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/GoPhoto-Genieo_a4d8367dc2df_GoPhoto.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/GoPhoto-Genieo_a4d8367dc2df3a85.bin`
