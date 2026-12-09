# [sample] Alien 中性名 video 伪装叠加假 JSON 加密载荷与印度 NPCI 交易密码规则逆向实样（`com.escape.glad` / `39ccc5d7`）

* **攻击类型**：高危权限诱导 · Android 银行木马中性工具伪装、加密载荷动态加载与无障碍/设备管理/通知监听三联提权
* **活跃时间与地区**：2023-03-06 · 针对印度 NPCI 交易密码与手机银行用户 · 实样大小 `1,681,197` 字节（内含 1 个未加壳 DEX，共 `2,128,528` 字节）
* **涉事软件与样本**：
  * **伪装应用与包名**：`video`（包名 `com.escape.glad`，`minSdk=20` → `targetSdk=29`）
  * **签名证书**：`CN=Android Debug, OU=Android, O=Unknown, C=US`
  * **恶意家族**：`Alien`
  * **高危组件与权限**：无障碍服务 `ojfiq`（`label="video"`，零 `description`）、设备管理器 `fnz`（空 `label`）、通知监听服务 `xjcpqhzmru`（乱码 `label="edxqppjkyu"`）；Manifest 声明 35 项权限（含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS` 等）
  * **关键载荷资产**：`assets/Rk.json`（`244,392` B 高熵加密载荷）、`assets/npci/npci_otp_rules.json`（`285` B）、`assets/2.f93ccaa4.chunk.js`（`297,820` B）、`guppy-default.min.css`（`27,090` B）
  * **SHA-256**：`39ccc5d7009aefac18891c70a16b857b98481d6f69800075e31900c4dc9ef000`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Alien_39ccc5d7009a_39ccc5d7009aefac18891c70a16b857b98481d6f69800075e31900c4dc9ef000.zip`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Alien_39ccc5d7009aefac.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：极简中性应用名伪装与加密载荷动态释放

* **行为序列与强迫交互**：
  1. 样本放弃冒充银行或知名浏览器品牌以规避品牌黑名单拦截，改用极简中性桌面名 `video`（包名 `com.escape.glad`）进行分发。
  2. 应用启动时，首先在 `Application.attachBaseContext` 阶段解密并动态装载伪装为 JSON 的高熵二进制载荷 `assets/Rk.json`（`244,392` B），将核心引导逻辑与恶意指令隐藏于运行时内存。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：影音播放功能强绑与无障碍 / 设备管理 / 通知监听权限诱导

* **行为序列与强迫交互**：
  1. 进入影音工具诱导流转后，此类功能强绑型木马通常以解锁视频播放或优化为由弹出阻断诱导框，引导用户跳转至系统「无障碍（Accessibility）」设置列表并定位开启服务（本包中服务类为 `ojfiq`，显示名称为 `video` 且无配置描述），在用户拒绝开启时可采用循环重弹阻断。
  2. 同步申请或诱导激活设备管理器 `fnz`（空名称 `label`）防止应用被轻易卸载，并注册通知监听服务 `xjcpqhzmru`（乱码标签 `edxqppjkyu`）以捕获金融推送与短信通知。
* **真实诱骗原话 / 界面文案**：本包实际诱导话术加密封装于 `assets/Rk.json` 动态载荷中（静态清单中无障碍 `description` 为空）；同系列影音功能强绑诱导流转见下方真机参照序列。

![阶段 2 实景（本机实拍·同序列系统界面参照）：影音播放功能强绑无障碍诱导 9 步真机流转参照，展示弹出视频观看诱导框后跳转 Accessibility 列表、请求无障碍控制并在拒权后循环重弹阻断](../../../../assets/samples/android/0a5a317859cc_utg_storyboard.png)

#### 阶段 3：印度 NPCI 交易密码与短信 OTP 定向拦截

* **行为序列与强迫交互**：
  1. 借助已获取的 `READ_SMS`、`RECEIVE_SMS`、通知监听及无障碍窗口内容读取权限，实时监控目标金融与支付流程。
  2. 读取包内预置规则文件 `assets/npci/npci_otp_rules.json`，精准识别并提取 6–8 位一次性验证码（`OTP`）与交易密码（`Your Transaction Password`），配合远控与覆盖层实施账户接管及资金盗转。
* **真实诱骗原话 / 界面文案**：

> **【目标匹配规则关键字（提取自 `assets/npci/npci_otp_rules.json`）】**
> * 规则匹配目标：6–8 位 `OTP` / `"Your Transaction Password"`

---

### 真实样本静态逆向与代码对抗特征

* **反分析与伪 JSON 加密加壳架构**：
  * 主 DEX（1 个未加壳 DEX，共 `2,128,528` 字节）在 `Application.attachBaseContext` 中动态读取并解密 `assets/Rk.json`（`244,392` 字节高熵二进制伪装 JSON），与同类 Cryptor 封包（如 `Octo` 家族 `xBI.json` / `JRY.json`）属于同源加密装载套路。
  * Manifest 与 DEX 明文命中 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS` 等高敏接口与权限。
* **跨家族黑产 Cryptor 资产复用实证**：
  * 本包内嵌的 `assets/2.f93ccaa4.chunk.js`（`297,820` 字节 Webpack 诱饵脚本）、`guppy-default.min.css`（`27,090` 字节）与 `assets/npci/npci_otp_rules.json`（`285` 字节），与同月捕获的 `Sova` 家族样本（`f3fc80a8`）完全一致，证实二者均由同一黑产 Cryptor 打包服务生成。
* **特权组件隐匿特征**：
  * 无障碍服务 `ojfiq` 将 `label` 设为中性词 `"video"` 且不提供任何 `description`；设备管理器 `fnz` 将 `label` 留空；通知监听服务 `xjcpqhzmru` 使用随机乱码 `label="edxqppjkyu"`，降低在系统权限列表中的可识别度。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无独立外部网页报告（本篇基于本地归档实样逆向剖析；关联事件档案见同目录 `[事件] Alien 集成TeamViewer远控与226应用覆盖Android银行木马.md`）
* **真实下载样本**：
  * SHA-256：`39ccc5d7009aefac18891c70a16b857b98481d6f69800075e31900c4dc9ef000`
  * 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Alien_39ccc5d7009a_39ccc5d7009aefac18891c70a16b857b98481d6f69800075e31900c4dc9ef000.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Alien_39ccc5d7009aefac.apk`
