# [事件] Serpent研究揭示针对macOS Apple Intelligence登录钥匙串令牌的三路径授权诱导与无头提取攻击

* **攻击类型**：权限与授权界面诱导 · 本地凭据/令牌窃取 · 跨设备令牌重放与配额滥用
* **活跃时间与地区**：2026 年 4 月披露（俄亥俄州立大学安全团队负责任披露，Apple 已确认分配 CVE、发放漏洞赏金并在 macOS 26.2 推出缓解补丁） · 全球 macOS Apple Intelligence 用户；实证环境为 M4 Mac mini 运行 macOS 26.0 (25A353) "Tahoe"。
* **涉事软件与样本**：受影响组件为 macOS Apple Intelligence 认证体系（涉及 `privatecloudcomputed`、`networkserviceproxy` 守护进程、`NetworkServiceProxy` 私有框架与 `tis.gateway.icloud.com` 签发的 `com.apple.NetworkServiceProxy.PrivateAccessTokens.LongLivedTokens` 令牌项）；攻击研究原型命名 `Serpent`；涉及本地接口包括 `SecItemCopyMatching` API 与 `/usr/bin/security` 系统工具；无在野固定恶意样本哈希（论文指出此类逻辑可轻易嵌入普通用户态第三方应用规模化部署）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：常规应用落地与本地令牌暴露面定位

* **行为序列与强迫交互**：
  1. 受害者在普通用户权限下下载并运行来自互联网、携带窃密逻辑的第三方 macOS 应用，全程无需提权。
  2. Apple Intelligence 采用基于 RFC 9578 Privacy Pass 的两阶段匿名令牌架构（有效期数日的 TGT 与约 12 小时有效的单次 OTT），在未修补版本中默认以当前用户可读形式存放在本地 `login` 钥匙串内，为普通权限进程提供统一提取入口。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 1 实景（报告原图）：Apple Intelligence 与 Private Cloud Compute 安全组件及两阶段令牌签发架构](../../../../assets/report_screenshots/p1_perm/arxiv-org-6ed09306dd_7c4c7c2f.png)

#### 阶段 2：三路径钥匙串授权突破（明面诱导 / 假弹窗骗密 / 漏洞绕过）

* **行为序列与强迫交互**：
  1. **路径一（直接弹窗诱导，Just Ask in Plain）**：恶意应用直接触发系统钥匙串授权弹窗；因开发者可自定义良性应用名且服务名晦涩难懂，普通用户在既有社区排查经验影响下易直接输入登录密码并点击 `"Allow"`（允许）或 `"Always Allow"`（始终允许）。
  2. **路径二（伪造认证弹窗，Fake an Authentication Prompt）**：为避免暴露钥匙串服务名意图，恶意程序效仿在野窃密木马（如 AMOS）弹出看似无害的仿冒认证输入框套取用户钥匙串口令。
  3. **路径三（结合钥匙串绕过漏洞，Keychain Bypass）**：若叠加类似历史 CVE-2017-7150 的钥匙串授权绕过机制，则可在完全无弹窗状态下静默获取访问权限。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（钥匙串授权诱导与伪造提示交互）】**
> * 原生授权路径依赖开发者自定义应用名与晦涩系统服务名，借用户习惯点击 `"Allow"`（允许）或 `"Always Allow"`（始终允许）；伪造路径则弹出看似无害的假认证弹窗以套取用户钥匙串登录密码。

#### 阶段 3：无头令牌提取与远端回传

* **行为序列与强迫交互**：
  1. 获得授权或密码后，恶意逻辑在用户无进一步感知的情况下，通过系统钥匙串查询接口或 `/usr/bin/security` 无头模式静默检索目标条目，解析其中经编码封装的 TGT 与 OTT 承载令牌。
  2. 窃取到的令牌被即时回传至攻击者远程服务器汇入令牌池，终端侧不再产生可见异常。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：跨设备令牌重放、封禁复活与无感知配额耗尽

* **行为序列与强迫交互**：
  1. 攻击者在自有 Mac 上替换对应钥匙串项并导入受害者 TGT/OTT 令牌；由于协议在设备资格验证后将令牌与原始硬件解绑，攻击机（即便自身配额已耗尽并被双阶段封禁）可立即冒用受害者身份恢复 Apple Intelligence 调用。
  2. 攻击者使用窃取 TGT 持续兑换并消耗每日数百万 token 的请求额度，或反复兑换丢弃 OTT 触发拒绝服务；由于缺乏用户侧令牌吊销机制，受害者仅看到服务暂不可用提示，误以为普通服务故障且在 TGT 过期前无法止损。
* **真实诱骗原话 / 界面文案**：

> **【原文披露受影响终端异常提示】**
> * `"Apple Intelligence is currently not available"`（Apple Intelligence 当前不可用——配额被盗用耗尽后向受害者呈现的常规故障式提示，无遭窃告警）

![阶段 4 实景（报告原图）：Apple Intelligence 两阶段令牌签发与请求校验协议时序图](../../../../assets/report_screenshots/p1_perm/arxiv-org-6ed09306dd_3358337e.png)

---

### 真实样本静态逆向与代码对抗特征

* **协议与存储层根因**：Apple Intelligence 的 `privatecloudcomputed` 通过 `NetworkServiceProxy` 私有框架及 XPC 接口调用系统 `Security` 框架读写 `login` 钥匙串；令牌仅靠签名密钥周期控制过期、不绑定终端硬件身份，且 PCC 节点侧的 TGT 强校验开关（`enforceTGTValidation`）默认关闭，使承载令牌在跨设备迁移后仍完全有效。
* **授权交互层脆弱性**：macOS 钥匙串默认以应用名与专业化内部服务名呈现授权请求，缺乏面向普通用户的风险语义解释，使其易同时遭受“原生弹窗盲点授权”与“仿冒密码框配合无头工具提取”两类社会工程学利用。
* **官方缓解与深层防御方向**：Apple 在 macOS 26.2 中将 TGT 迁移至受 AMFI 内核级受限授权组（`keychain-access-groups: apple`）保护的 iCloud 钥匙串以阻断常规用户态读取；论文进一步指出仍需结合缩短 TGT 签名密钥周期、消除本地明文可检索存储（如依赖 Secure Enclave 硬件隔离或仅内存驻留）及强化令牌与合法设备的密码学绑定，并辅以端侧对异常钥匙串导出行为的监控。

![静态与缓解分析实景（报告原图）：macOS 26.2 缓解更新后 TGT 条目迁移至 iCloud 钥匙串并限定 apple 访问组](../../../../assets/report_screenshots/p1_perm/arxiv-org-6ed09306dd_5c8daa32.png)

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Too Private to Tell: Practical Token Theft Attacks on Apple Intelligence - arXiv:2604.15637](https://arxiv.org/html/2604.15637v1)
