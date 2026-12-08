# [事件] macOS Dock Tile插件持久化与免密本地提权边界分析（Iru）

> **所属分类**：`[高危权限诱导] Permission Inducement` ｜ **平台**：macOS ｜ **细分缺口**：M3/M4 Dock Tile 插件持久化与免密本地提权边界分析（Iru）  
> **漏洞/事件标识**：`Iru — macOS Dock Tile Plugins Privilege Escalation` ｜ **公开日期**：2024-07-19 ｜ **采集批次**：`Hop 236B`（`v9.5.0`）

## 1. 核心机制与权限边界绕过分析
Iru（Csaba Fitzl）披露 macOS 桌面程序坞图标插件（Dock Tile Plugins）的持久化与本地提权风险：Dock 进程在渲染应用图标动态状态时会加载应用包内声明的 Dock Tile 插件，若边界校验与签名约束不足，恶意载荷可借受信任系统或高权限应用上下文实现隐蔽持久化与免密权限提升。

## 2. 界面诱骗与交互利用面（§0）
隐藏于日常可见的 macOS 底部 Dock 图标渲染流程之中，触发加载时完全不产生系统登录项通知或密码弹窗。

## 3. 端侧行为序列
1. 本地低权限载荷利用受影响应用的 Dock Tile 插件机制植入或劫持插件加载路径。
2. 当系统 Dock 进程刷新图标状态时自动加载目标插件，跳过常规用户登录项审批提示。
3. 恶意插件借宿主上下文维持隐蔽持久化或进一步突破权限边界。

## 4. 典型诱骗话术 / 弹窗主体伪造特征
> 依托桌面 Dock 常规图标刷新机制隐蔽执行，用户界面零登录项新增通知与零密码框提示。

## 5. 四层协同防御矩阵（SCHEMA v2.3）
| 防御层 | 检测与拦截策略 |
| :--- | :--- |
| **SG（系统守卫）** | 保持 macOS 安全补丁更新以收紧 Dock Tile 插件代码签名与沙箱约束。 |
| **HSDR（端侧检测响应）** | 监控 Dock 关联进程加载来自非常规路径或未公证签名的第三方 `.docktileplugin` 模块。 |
| **page-tagger（界面识别）** | 对宣称可美化 Dock 图标、添加动态小组件但未经官方公证的第三方桌面增强工具发出风险提示。 |
| **3B Agent（端侧智能体）** | 检测到 Dock 进程载入未知低信誉插件并触发非常规系统调用或外联时立即阻断。 |

## 6. 一手来源与溯源证据
- [Iru (2024-07-19) — Dock Tile Plugins Could Be Used to Escalate Privileges](https://www.iru.com/blog/dock-tile-plugins-persistence)
