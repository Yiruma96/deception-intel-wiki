# [事件] Android密码管理器FLAG_SECURE误用致录屏与截屏泄露口令（Doyensec）

> **所属分类**：`[高危权限诱导] Permission Inducement` ｜ **平台**：Android ｜ **细分缺口**：A6 现代 Android 密码管理器 `FLAG_SECURE` 误用致录屏与截屏泄露明文口令  
> **漏洞/事件标识**：`Doyensec — Android Password Managers FLAG_SECURE Misuse` ｜ **公开日期**：2019-08-22 ｜ **采集批次**：`Hop 237A`（`v9.5.5`）

## 1. 核心机制与权限边界绕过分析
Doyensec 审计多款主流 Android 密码管理器，揭示窗口安全标志 `FLAG_SECURE` 的广泛误用（如仅保护主界面而遗漏弹窗、自动填充浮层、二次对话框或切换缩略图）：导致具备录屏（`MediaProjection`）或截图能力的远控木马可在用户查看或填充密码时直接录下明文口令。

## 2. 界面诱骗与交互利用面（§0）
用户基于密码管理器“防截屏/防录屏保护”的安全预期放心展示口令，却因二级窗口未继承 `FLAG_SECURE` 在屏幕共享或恶意录屏中被明文捕获。

## 3. 端侧行为序列
1. 恶意远控应用通过诱导获取 `MediaProjection` 录屏或屏幕共享权限并在后台持续录制。
2. 用户打开密码管理器查看账号密码，触发未正确设置 `FLAG_SECURE` 的二级弹窗或自动填充界面。
3. 录屏流直接清晰捕获明文主密码或站内口令，彻底击穿密码库防录屏保护预期。

## 4. 典型诱骗话术 / 弹窗主体伪造特征
> 在客服指导共享屏幕或后台恶意录屏场景下，诱导用户打开密码管理器核对账号信息完成明文窃取。

## 5. 四层协同防御矩阵（SCHEMA v2.3）
| 防御层 | 检测与拦截策略 |
| :--- | :--- |
| **SG（系统守卫）** | 高敏金融与密码管理器应用必须对全部 Activity、Dialog、PopupWindow 与自动填充浮层统一强制启用 `FLAG_SECURE`。 |
| **HSDR（端侧检测响应）** | 监测具备 `MediaProjection` 录屏权限的第三方应用在密码管理器或银行客户端前台活跃时持续高帧率截屏。 |
| **page-tagger（界面识别）** | 在屏幕共享或录屏激活状态下，当用户即将切换至密码管理器或银行密码页时弹出强视觉遮蔽警告。 |
| **3B Agent（端侧智能体）** | 检测到密码管理器或支付密码界面处于前台且存在非信任录屏会话时自动暂停录屏输出。 |

## 6. 一手来源与溯源证据
- [Doyensec (2019-08-22) — Modern Android Password Managers and FLAG_SECURE Misuse](https://blog.doyensec.com/2019/08/22/modern-password-managers-flag-secure.html)
