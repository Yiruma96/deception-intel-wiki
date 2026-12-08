# [事件] Android悬浮窗权限SYSTEM_ALERT_WINDOW诱导与仿冒登录叠加（NowSecure）

> **所属分类**：`[高危权限诱导] Permission Inducement` ｜ **平台**：Android ｜ **细分缺口**：A5 `SYSTEM_ALERT_WINDOW` 悬浮窗叠加权限诱导与仿冒登录页窃密  
> **漏洞/事件标识**：`NowSecure — Android Overlay Malware & SYSTEM_ALERT_WINDOW` ｜ **公开日期**：2017-05-25 ｜ **采集批次**：`Hop 238A`（`v9.6.0`）

## 1. 核心机制与权限边界绕过分析
NowSecure 系统拆解 Android `SYSTEM_ALERT_WINDOW`（“显示在其他应用上层”）权限被手电筒、工具类伪装应用滥用的完整攻击链：即便上架官方商店的恶意应用，一旦诱导用户授予悬浮窗权限，便可在受害者启动 Skype、银行等目标应用时覆盖高仿登录页，待用户提交账密后再隐去覆盖层呈现真实页面。

## 2. 界面诱骗与交互利用面（§0）
利用用户对聊天泡泡、悬浮球等常见悬浮窗功能的熟悉感降低警觉，在目标应用启动瞬间无缝替换登录表单。

## 3. 端侧行为序列
1. 用户下载伪装手电筒或系统工具的恶意应用并同意授予“显示在其他应用上层”权限。
2. 恶意应用监听目标通讯或银行应用启动，在真实登录页上方弹出像素级仿冒覆盖层。
3. 用户输入凭据后数据被回传 C2，覆盖层随即消失以掩盖异常痕迹。

## 4. 典型诱骗话术 / 弹窗主体伪造特征
> 先以“开启快捷悬浮开关”诱导授予悬浮窗权限，再以高仿目标应用“会话过期请重新登录”覆盖层套取账密。

## 5. 四层协同防御矩阵（SCHEMA v2.3）
| 防御层 | 检测与拦截策略 |
| :--- | :--- |
| **SG（系统守卫）** | 在敏感登录与支付界面启用防遮挡保护（`filterTouchesWhenObscured` / 隐藏非系统覆盖层），限制工具类应用获取悬浮窗权限。 |
| **HSDR（端侧检测响应）** | 监测非金融/非通讯类应用持有 `SYSTEM_ALERT_WINDOW` 并在目标敏感应用切换至前台时立即创建全屏输入窗口。 |
| **page-tagger（界面识别）** | 识别与前台宿主包名不匹配的第三方悬浮登录表单与仿冒密码输入框。 |
| **3B Agent（端侧智能体）** | 检测到未知悬浮窗覆盖银行或即时通讯登录界面时立即撤除遮罩并向用户示警。 |

## 6. 一手来源与溯源证据
- [NowSecure (2017-05-25) — Android Overlay Malware and the System Alert Window Permission Explained](https://www.nowsecure.com/blog/2017/05/25/android-overlay-malware-system-alert-window-permission/)
