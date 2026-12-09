# [sample] 拉美酒旅攻击团伙 TA558 2023-09 伪随机置换加密脚本 ANIMAL.wsf（线性同余置换 JScript 载荷实样）

* **攻击类型**：APT 定向鱼叉攻击 · 伪装业务附件的 Windows Script File（`.wsf`）脚本投递（线性同余伪随机字符置换算法还原恶意 JScript 并投放远控木马）
* **活跃时间与地区**：2023-09-21（首次捕获/归档） · 拉丁美洲地区（归属长期定向渗透拉美酒店、旅游与航空业的威胁组织 TA558） · 原文未披露具体发案数、感染量或受害机构名单
* **涉事软件与样本**：诱饵脚本 `ANIMAL.wsf`（Windows Script File，`4,384` 字节 / `4.38 KB`，内嵌微软官方示例标签 `<job id="IncludeExample">`） · 执行宿主 `wscript.exe` · 威胁组织/家族标签 `TA558`（`TA558-PRNGPermute-WSF`；关联远控载荷集群含 `RevengeRAT` / `AsyncRAT` / `LodaRAT`） · 关联档案 `[[[APT] TA2541投递云盘托管的航空零部件询价与包机行程双扩展名脚本植入AsyncRAT案]]` · SHA-256：`355440683f3a5acfa576e278ae407edf38a17d2350ec5359de49c37b714fe4ef` · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/TA558-PRNGPermute-WSF_355440683f3a_355440683f3a5acfa576e278ae407edf38a17d2350ec5359de49c37b714fe4ef.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/TA558-PRNGPermute-WSF_355440683f3a5acf.wsf`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冒充酒店预订或旅客询单投递 `.wsf` 附件

* **行为序列与强迫交互**：
  1. 长期针对拉美酒店、旅游与航空业的威胁团伙 `TA558`，以酒店预订或旅客询单为业务掩护，向拉美酒旅前台或业务人员投递 `.wsf` 脚本附件 `ANIMAL.wsf`（4,384 字节）。
  2. 脚本文件外部虽为可执行 `.wsf` 格式，但文件内部无明文诱饵文案或明文 C2 地址，依赖邮件社会工程引导受害者双击打开。
* **真实诱骗原话 / 界面文案**：

> **【伪装诱饵文件名】**
> * `"ANIMAL.wsf"`（随冒充酒店预订或旅客询单邮件投递的 `.wsf` 附件；脚本本体未含诱饵文本）

#### 阶段 2：双击触发 `wscript.exe` 加载官方示例包装脚本

* **行为序列与强迫交互**：
  1. 受害者双击 `ANIMAL.wsf` 后，Windows 脚本宿主 `wscript.exe` 解析执行该 XML 结构脚本。
  2. 脚本开头保留微软官方示例模板标签 `<job id="IncludeExample">`，内部包含一段经字符位置彻底打乱的 JScript 载荷与解密函数 `gSp(e)`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：线性同余伪随机置换 `gSp(e)` 运行期瞬间还原载荷

* **行为序列与强迫交互**：
  1. 脚本放弃常规 Base64 或 XOR 编码，转而调用紧凑的确定性伪随机字符置换函数 `gSp(e)`：以固定种子 `g=1349072` 循环计算 `k=g*(a+317)+(g%18462)`、`m=g*(a+542)+(g%14069)` 及 `g=(k+m)%7133406`，对打乱的字符数组执行两两交换。
  2. 在 `wscript.exe` 运行期瞬间还原完整恶意 JScript 代码，随后经尾部 `CNr` 组合调用 `mAE(5910)` 并返回 `4749` 触发后续执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：动态解密 C2 并下载驻留远控窃密木马

* **行为序列与强迫交互**：
  1. 解混淆还原后的 JScript 在运行期动态生成远控载荷下载地址（该地址不在静态明文字节中出现）。
  2. 随后下载并驻留 `TA558` 远控窃密套件（通常投递 `RevengeRAT`、`AsyncRAT` 或 `LodaRAT` 等集群载荷），盗取酒店预订系统客户信用卡信息与后台登录凭据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **伪随机置换函数 `gSp` 核心源码片段（实样 `35544068...wsf`，`4,384` 字节）**：
```xml
<job id='IncludeExample'><script language='JScript'>
...
function gSp(e){var g=1349072; ... k=g*(a+317)+(g%18462); m=g*(a+542)+(g%14069); ... g=(k+m)%7133406; return o.join('')}
```
* **关键规避与混淆特征**：
  * **微软官方模板标签包装**：文件头使用 `<job id="IncludeExample">` 包装，借官方脚本示例结构降低静态异常感。
  * **线性同余位置置换密码（LCG Permutation Cipher）**：直接对整段恶意 JScript 的字符数组做确定性伪随机位置对调，完全规避基于编码特征（Base64/Hex/XOR）的静态解混淆规则。
  * **零明文网络指标**：静态全文经过 `gSp()` 打乱后，尾部经 `CNr` 组合执行 `mAE(5910)` 并 `return 4749`，静态字节中不出现任何明文 URL 或域名，通信地址仅在运行期解密生成。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本档案基于原样本归档记录及本地实样静态取证整理，关联事件档案 `wiki/[APT攻击] APT Campaigns/[APT] TA2541投递云盘托管的航空零部件询价与包机行程双扩展名脚本植入AsyncRAT案.md`）
* **真实下载样本**：
  * 来源池：`live_malwarebazaar` · 完整 SHA-256：`355440683f3a5acfa576e278ae407edf38a17d2350ec5359de49c37b714fe4ef`
  * 本地样本总库原始归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/TA558-PRNGPermute-WSF_355440683f3a_355440683f3a5acfa576e278ae407edf38a17d2350ec5359de49c37b714fe4ef.zip`
  * 本地样本总库解包实样：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/TA558-PRNGPermute-WSF_355440683f3a5acf.wsf`
  * 语料库离线归档路径：[355440683f3a5acfa576e278ae407edf38a17d2350ec5359de49c37b714fe4ef.wsf](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/355440683f3a5acf/355440683f3a5acfa576e278ae407edf38a17d2350ec5359de49c37b714fe4ef.wsf)、[355440683f3a5acfa576e278ae407edf38a17d2350ec5359de49c37b714fe4ef.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/355440683f3a5acfa576e278ae407edf38a17d2350ec5359de49c37b714fe4ef.zip)
