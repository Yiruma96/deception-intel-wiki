---
type: sample-analysis
title: "Windows 2023-11 IcedID（首次入库顶级银行木马/勒索前哨）光盘映像 188_JDHSY373DE34DE.iso（打包 rundll32 + 伪装开源 wxWidgets 3.1.3 定制 DLL 侧载实样）"
track: "密码框诱导"
platform: "Windows"
family: "IcedID-WxWidgetsDLL-ISO"
sha256: "a5124f400e74fcbc68fa4f6ce7af9379bdb7a3bdcc54da85f4700ac6ef499f94"
sample_date: "2023-11-28"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a5124f400e74fcbc/a5124f400e74fcbc68fa4f6ce7af9379bdb7a3bdcc54da85f4700ac6ef499f94.iso"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/a5124f400e74fcbc68fa4f6ce7af9379bdb7a3bdcc54da85f4700ac6ef499f94.zip"
parent_page: "[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链.md"
attack_surface: ["Windows-ISO-DiskMount-MotWBypass", "Banking-Trojan-Loader"]
coercion_mechanisms: ["numbered-document-iso-disk-mount-lure"]
evasion_techniques: ["iso-container-motw-bypass", "trojanized-wxwidgets-313-custom-dll-masquerade"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# Windows 2023-11 IcedID（首次入库顶级银行木马/勒索前哨）光盘映像 188_JDHSY373DE34DE.iso（打包 rundll32 + 伪装开源 wxWidgets 3.1.3 定制 DLL 侧载实样）

> 归属主线：`密码框诱导` | 平台：`Windows` | 家族：`IcedID-WxWidgetsDLL-ISO` | 关联事件页：[[[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `a5124f400e74fcbc68fa4f6ce7af9379bdb7a3bdcc54da85f4700ac6ef499f94` |
| **归档 SHA-256（MalwareBazaar）** | `a5124f400e74fcbc68fa4f6ce7af9379bdb7a3bdcc54da85f4700ac6ef499f94` |
| **原始样本名 / 格式 / 体积** | `188_JDHSY373DE34DE.iso` / `iso` / `1,646,592` bytes |
| **捕获时间 / 家族标签** | `2023-11-28` / `IcedID` |
| **本地解压样本路径（永久留存）** | [a5124f400e74fcbc68fa4f6ce7af9379bdb7a3bdcc54da85f4700ac6ef499f94.iso](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/a5124f400e74fcbc/a5124f400e74fcbc68fa4f6ce7af9379bdb7a3bdcc54da85f4700ac6ef499f94.iso) |
| **本地原始加密归档（永久留存）** | [a5124f400e74fcbc68fa4f6ce7af9379bdb7a3bdcc54da85f4700ac6ef499f94.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/a5124f400e74fcbc68fa4f6ce7af9379bdb7a3bdcc54da85f4700ac6ef499f94.zip) |

## 2. 核心逆向发现与攻击手法剖析

补齐顶级银行木马与勒索初始访问生态（`Latrodectus` 前身）的 **全库首例 `IcedID`（BokBot）实样 `188_JDHSY373DE34DE.iso`**（1.64 MB）。样本利用 `.iso` 磁盘映像绕过 Windows MotW 限制，并在内部将核心恶意 DLL 深度伪装为知名跨平台 C++ 开源 GUI 库 **`wxWidgets 3.1.3`** 的定制编译动态库 **`wxmsw313ud_html_vc_x64_custom.dll`**（甚至保留完整逼真的 C++ 导出符号与调试路径 `D:\pgBuild64\wxWidgets-3.1.3\lib\vc_x64_dll\wxmsw313ud_html_vc_x64_custom.pdb`），通过 `rundll32.exe` 激活 `IcedID` 注入浏览器窃取网银凭据并为勒索团伙铺路。

### 实测字节级取证证据
- ISO 内 `rundll32` + 伪 `wxWidgets 3.1.3` DLL 铁证：提取 `rundll32[.]exe`、`wxmsw313ud_html_vc_x64_custom[.]dll`、`D:\pgBuild64\wxWidgets-3[.]1[.]3\lib\vc_x64_dll\wxmsw313ud_html_vc_x64_custom[.]pdb`（1,646,592 字节）。

## 3. 端到端诱骗与执行链条

以邮件附件/链接投递 `188_JDHSY373DE34DE.iso` 诱骗双击挂载 -> 内部 LNK 借 `rundll32.exe` 加载伪装 `wxWidgets` DLL -> 驻留并注入浏览器执行 `IcedID` 凭据盗取与内网渗透。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对下载来源 `.iso` 内包含 LNK 调用 `rundll32.exe` 加载同目录自定义 DLL 直接 100% 静态判黑；`HSDR` 阻断从新挂载虚拟光驱执行 `rundll32.exe` 加载未签名 DLL。
