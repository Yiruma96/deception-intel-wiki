# [事件] Android假AI修图网页诱导Chrome文件访问API勒索相册（CheckPoint）

> **所属分类**：`[高危权限诱导] Permission Inducement` ｜ **平台**：Android ｜ **细分缺口**：A2/A5 假 AI 修图网页诱导 Android Chrome 文件系统访问 API 授权  
> **漏洞/事件标识**：`Check Point Research — Browser-Only Android Photo Ransomware` ｜ **公开日期**：2026-07-01 ｜ **采集批次**：`Hop 233A`（`v9.3.5`）

## 1. 核心机制与权限边界绕过分析
Check Point Research 披露无需安装 APK、无需浏览器漏洞与 Root 权限的纯浏览器端权限诱导链：攻击者构造假 AI 图像增强/修图网页，诱导 Android Chrome 用户在原生 File System Access API 授权框中开放整个相册目录读写权限，从而直接在浏览器上下文加密或篡改本地个人照片。

## 2. 界面诱骗与交互利用面（§0）
以“免费 AI 一键高清修复相册”网页交互作为合理借口，诱导用户在 Chrome 目录选择与读写权限确认框中点击“允许”。

## 3. 端侧行为序列
1. 用户通过广告或社交链接访问伪装 AI 图像增强工具的恶意网页。
2. 网页提示需选择本地照片目录以批量修复，触发 Android Chrome 原生文件夹读写权限弹窗。
3. 用户点击授权后，网页脚本即获得目标相册目录读写权并实施静默窃取或加密勒索。

## 4. 典型诱骗话术 / 弹窗主体伪造特征
> “请选择您的相册文件夹并点击允许，AI 将为您自动无损高清修复全部照片。”

## 5. 四层协同防御矩阵（SCHEMA v2.3）
| 防御层 | 检测与拦截策略 |
| :--- | :--- |
| **SG（系统守卫）** | 收紧移动浏览器对敏感个人相册目录的批量写入授权提示，强化目录级权限的二次高危风险提醒。 |
| **HSDR（端侧检测响应）** | 监测移动浏览器上下文在获得本地目录授权后短时间内对大量图片文件执行连续覆盖写入或加密操作。 |
| **page-tagger（界面识别）** | 识别以“在线 AI 修图/相册清理”为名请求整目录本地读写权限的可疑未知站点。 |
| **3B Agent（端侧智能体）** | 发现外部网页通过浏览器文件接口对用户相册目录发起批量修改或加密写入时立即中断并撤销授权。 |

## 6. 一手来源与溯源证据
- [Check Point Research (2026-07-01) — Browser-Only Ransomware: File System Access API Abuse on Android Chrome](https://research.checkpoint.com/2026/browser-only-ransomware-from-llm-hallucinations-to-a-practical-attack-technique/)
