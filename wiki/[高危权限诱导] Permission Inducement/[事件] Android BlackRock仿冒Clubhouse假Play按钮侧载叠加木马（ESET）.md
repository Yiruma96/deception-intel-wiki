# [事件] Android BlackRock仿冒Clubhouse假Play按钮侧载叠加木马（ESET）

> **所属分类**：`[高危权限诱导] Permission Inducement` ｜ **平台**：Android ｜ **细分缺口**：A1/A5 BlackRock 仿冒 Clubhouse 假 Google Play 按钮侧载与 458 应用悬浮窗叠加  
> **漏洞/事件标识**：`ESET WeLiveSecurity — BlackRock Posing as Clubhouse` ｜ **公开日期**：2021-03-18 ｜ **采集批次**：`Hop 233A`（`v9.3.5`）

## 1. 核心机制与权限边界绕过分析
ESET 披露仿冒热门语音社交应用 Clubhouse 官网的钓鱼站：页面伪造“Get it on Google Play”官方徽章按钮，实际点击后直接触发本地 APK 下载，投放 **BlackRock** 银行木马，针对全球 458 款金融、加密交易所、购物与社交应用实施动态悬浮窗叠加窃取登录凭据。

## 2. 界面诱骗与交互利用面（§0）
借热点稀缺 App 的“官方 Play 下载徽章”视觉欺骗完成侧载，随后在受害者打开正规银行/社交应用时精准覆盖高仿登录页。

## 3. 端侧行为序列
1. 用户访问仿冒 Clubhouse 的钓鱼站并点击伪造的“Get it on Google Play”按钮直接下载 APK。
2. 安装完成后恶意程序诱导授予无障碍与悬浮窗叠加权限以监控前台应用启动。
3. 当用户打开目标金融或社交 App 时弹出对应高仿悬浮登录页，实时截获账号密码与验证码。

## 4. 典型诱骗话术 / 弹窗主体伪造特征
> 伪造热门应用官网与官方商店下载按钮诱导侧载，再借目标银行高仿登录覆盖层套取凭据。

## 5. 四层协同防御矩阵（SCHEMA v2.3）
| 防御层 | 检测与拦截策略 |
| :--- | :--- |
| **SG（系统守卫）** | 对网页点击“商店徽章”却直接触发本地 APK 下载而非跳转官方商店的行为实施拦截。 |
| **HSDR（端侧检测响应）** | 监测侧载应用启用无障碍监听窗口切换并在金融应用启动瞬间弹出全屏 WebView 覆盖层。 |
| **page-tagger（界面识别）** | 识别网页中伪造 Google Play 徽章却直链 APK 下载的钓鱼页面与高仿银行覆盖层。 |
| **3B Agent（端侧智能体）** | 发现非金融侧载应用在银行/钱包应用前台活跃时强行覆盖悬浮窗口立即终止并告警。 |

## 6. 一手来源与溯源证据
- [ESET WeLiveSecurity (2021-03-18) — Beware Android Trojan (BlackRock) Posing as Clubhouse App](https://www.welivesecurity.com/2021/03/18/beware-android-trojan-posing-clubhouse-app/)
