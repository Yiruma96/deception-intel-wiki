# [sample] WinZIP_MetaStealer_750MB_BloatBomb_Video0045_ecb97da9（2022-04-18 MetaStealer 伪视频压缩包 Video_0045.mp4.zip 与 750 MiB 膨胀 .scr 载荷实样）

* **攻击类型**：初始访问 / 防御规避 · 伪装手机视频与相册图片混装的 `.mp4.scr` 双扩展名投递及超高压缩比体积膨胀炸弹
* **活跃时间与地区**：2022-04-18 首次捕获（MalwareBazaar 归档） · 面向 Windows 桌面端用户；原档案未披露具体受害地区、感染规模与涉案金额
* **涉事软件与样本**：
  * **诱饵载体与 ZIP 内部成员**：归档原始交付名 `Video_0045.mp4.zip`（实测 `2,273,186` 字节，ZIP 魔数 `504b0304`）；中央目录实测含 5 个成员——可执行屏幕保护载荷 `Video_0045.mp4.scr`（未压缩 `786,450,408` 字节 / `750.02 MiB`，压缩后 `822,962` 字节，压缩比 `955.6:1`）及 4 个陪衬 JPEG 图片 `img0040.jpeg`、`img0041.jpg`、`img0065.jpg`、`img0076.jpg`
  * **恶意家族与情报标签**：`MetaStealer` / `Redline`（MalwareBazaar 情报标签：`750mb, metastealer, Redline, zip`）
  * **域名与界面边界**：本地归档容器内无内嵌 URL、代码签名及假密码框 UI
  * **SHA-256**：`ecb97da92850d3fc9d5b741af12a2fd9953c4415cd5e31e7cb1bcfaec7f42357`（加密归档包 SHA-256：`e061c2acc15e1dbeafd0ff1f4938d7fd78522003f7dc3feca1d4ce04d299c7cd`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/MetaStealer_ecb97da92850_ecb97da92850d3fc9d5b741af12a2fd9953c4415cd5e31e7cb1bcfaec7f42357.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/MetaStealer_ecb97da92850d3fc.zip`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪视频命名与相册图片混装投递

* **行为序列与强迫交互**：
  1. 攻击者以常见相机/手机拍摄编号格式命名归档 `Video_0045.mp4.zip`，利用目标对“视频影像文件”的好奇心或业务核查惯性诱导下载与解压。
  2. 压缩包内除伪视频可执行文件 `Video_0045.mp4.scr` 外，刻意混入 4 张同系列编号的 `.jpeg/.jpg` 图片，使解压文件夹在缩略图或列表视图中呈现正常相册假象。
* **真实诱骗原话 / 界面文案**：

> **【伪视频载体与相册混装文件名（情报归档与 ZIP 实测）】**
> * 交付压缩包名：`"Video_0045.mp4.zip"`；内嵌双扩展名可执行成员：`"Video_0045.mp4.scr"`（配合 `"img0040.jpeg"`、`"img0041.jpg"`、`"img0065.jpg"`、`"img0076.jpg"` 混装伪装）

#### 阶段 2：`.mp4.scr` 双扩展名伪装与 `750 MiB` 体积膨胀绕过

* **行为序列与强迫交互**：
  1. Windows 默认隐藏已知文件扩展名时，`Video_0045.mp4.scr` 在资源管理器中视觉呈现近似 `Video_0045.mp4`，诱导用户误以为是普通媒体视频而双击执行。
  2. `Video_0045.mp4.scr` 在归档内仅占 `822,962` 字节，解压瞬间膨胀至 `786,450,408` 字节（`750.02 MiB`，单成员压缩比高达 `955.6:1`），以此击穿云沙箱与杀毒引擎常见的单文件扫描大小上限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：`.scr` 载荷运行与静态边界说明

* **行为序列与强迫交互**：
  1. 受害者双击运行 `.scr` 屏保可执行格式后，依据 MalwareBazaar 情报归属执行 `MetaStealer` / `Redline` 凭据窃取逻辑。
  2. 静态分析边界说明：本地取证已从 ZIP 中央目录头实测确认 5 个成员名称及 `750 MiB` 体积膨胀；内层 `.scr` 二进制未展开分析，家族归属及窃密行为依据原档案情报标签，容器内不含任何假密码输入框。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **ZIP 中央目录头 5 成员实测结构**：
```text
外层容器: 标准 ZIP (Magic = 504b0304), 全重 2,273,186 bytes
中央目录成员清单:
  1) Video_0045.mp4.scr | 未压缩 786,450,408 B (750.02 MiB) | 压缩后 822,962 B | 压缩比 ~955.6 : 1
  2) img0040.jpeg       | 未压缩 920,272 B                  | 压缩后 919,236 B
  3) img0041.jpg        | 未压缩 237,381 B                  | 压缩后 214,681 B
  4) img0065.jpg        | 未压缩 264,318 B                  | 压缩后 237,938 B
  5) img0076.jpg        | 未压缩 95,802 B                   | 压缩后 77,661 B
```
* **架构原理与防御缓解措施**：
  * **架构原理**：融合“真实图片混装相册诱饵 + `.mp4.scr` 双扩展名视觉欺骗 + 955:1 超高压缩比体积膨胀”，在不增大投递包体积的情况下绕过检测引擎体积阈值并诱导人工双击。
  * **防御缓解措施**：在不解压落盘前提下直接校验 ZIP 中央目录头，对压缩比畸高、未压缩体积超常且混杂图片命名的 `.scr`/`.exe` 成员即时阻断；终端策略层面默认展示完整文件扩展名并限制运行未知来源 `.scr` 文件。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案依据原样本归档记录及本地落盘 ZIP 实样静态核验整理）。
* **真实下载样本**：
  * MalwareBazaar 样本归档（SHA-256：`ecb97da92850d3fc9d5b741af12a2fd9953c4415cd5e31e7cb1bcfaec7f42357`）：[https://bazaar.abuse.ch/sample/ecb97da92850d3fc9d5b741af12a2fd9953c4415cd5e31e7cb1bcfaec7f42357/](https://bazaar.abuse.ch/sample/ecb97da92850d3fc9d5b741af12a2fd9953c4415cd5e31e7cb1bcfaec7f42357/)
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/MetaStealer_ecb97da92850_ecb97da92850d3fc9d5b741af12a2fd9953c4415cd5e31e7cb1bcfaec7f42357.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/MetaStealer_ecb97da92850d3fc.zip`
