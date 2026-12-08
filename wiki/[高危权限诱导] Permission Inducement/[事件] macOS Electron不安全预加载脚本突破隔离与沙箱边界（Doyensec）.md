# [事件] macOS Electron不安全预加载脚本突破隔离与沙箱边界（Doyensec）

> **所属分类**：`[高危权限诱导] Permission Inducement` ｜ **平台**：macOS ｜ **细分缺口**：M1/M3 Electron 不安全 `preload.js` 预加载脚本突破上下文隔离与沙箱边界  
> **漏洞/事件标识**：`Doyensec — Subverting Electron Apps via Insecure Preload` ｜ **公开日期**：2019-04-03 ｜ **采集批次**：`Hop 237B`（`v9.5.5`）

## 1. 核心机制与权限边界绕过分析
Doyensec 系统总结 macOS Electron 桌面应用中四类不安全 `preload.js` 预加载脚本缺陷（包括将 Node 全局对象或 `ipcRenderer` 无过滤暴露至渲染层、未开启 `contextIsolation` 导致原型链污染，以及内部 IPC 通道未隔离致渲染层滥用 `ELECTRON_BROWSER_REQUIRE` 调起 `child_process`），使网页注入可直接逃逸渲染沙箱并继承宿主 TCC 权限。

## 2. 界面诱骗与交互利用面（§0）
在日常通讯与办公桌面客户端（如文中提及的早期 Discord 等案例）正常渲染外部消息或链接时静默触发本地代码执行，无新增权限弹窗。

## 3. 端侧行为序列
1. 恶意链接或注入脚本在启用了不安全预加载脚本的 macOS Electron 桌面应用渲染窗口中执行。
2. 脚本利用暴露的预加载接口或未隔离内部 IPC 通道突破渲染器沙箱限制。
3. 在宿主桌面应用进程上下文中执行本地系统命令并继承其已获批的音视频与文件 TCC 权限。

## 4. 典型诱骗话术 / 弹窗主体伪造特征
> 隐藏于日常聊天消息卡片或内置网页预览中，用户仅正常浏览即完成沙箱逃逸与权限继承。

## 5. 四层协同防御矩阵（SCHEMA v2.3）
| 防御层 | 检测与拦截策略 |
| :--- | :--- |
| **SG（系统守卫）** | Electron 应用必须强制开启 `contextIsolation` 与 `sandbox`，仅通过 `contextBridge` 最小化暴露经严格校验的受控接口。 |
| **HSDR（端侧检测响应）** | 在 Endpoint Security 中监控 Electron 渲染或主进程在无正常用户交互下派生异常 Shell 或子进程。 |
| **page-tagger（界面识别）** | 拦截在桌面通讯软件内投递的异常跨站利用链接与恶意预览页面。 |
| **3B Agent（端侧智能体）** | 检测到通讯或办公类 Electron 客户端异常调用子进程执行未知系统命令时立即终止并告警。 |

## 6. 一手来源与溯源证据
- [Doyensec (2019-04-03) — Subverting Electron Apps via Insecure Preload](https://blog.doyensec.com/2019/04/03/subverting-electron-apps-via-insecure-preload.html)
