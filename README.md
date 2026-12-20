# ERP系统 iOS App（iPhone IPA）

把手机端 ERP（`http://8.166.139.192:8080/`）用 WKWebView 封装成 iPhone App。

## 说明

- 默认连接：`http://8.166.139.192:8080/`（在 `ERPSystem/WebViewController.swift` 里改 `serverURL`）
- 已开启 HTTP 明文访问（`NSAllowsArbitraryLoads`）
- 支持：登录状态持久化、下拉刷新、左右滑动前进后退、JS 弹窗、文件上传（文件选择器）、Excel/PDF 等下载（完成后弹出分享/存储面板）、外部链接用 Safari 打开、断网提示页 + 重试
- 界面：全屏 WebView，顶部状态栏区域为蓝色与页面头部衔接，启动无白屏（白底 LaunchScreen）

## 构建方式

在 Windows 上无法直接编译 iOS 工程，使用 GitHub Actions 的 macOS 云端构建（`.github/workflows/build.yml`）：

1. 在 GitHub 建一个公开仓库并推上本目录代码
2. Actions 自动执行：`xcodegen generate` → `xcodebuild`（不签名）→ 打包 `Payload/ERPSystem.app` → 生成 `ERPSystem-1.0.0-unsigned.ipa` 并发布到 Releases
3. 从 Releases 下载 IPA

本地文件说明：

| 文件 | 说明 |
|---|---|
| `project.yml` | XcodeGen 工程配置（bundle id `com.erp.desktop`，iOS 15+，仅 iPhone） |
| `ERPSystem/AppDelegate.swift` | 入口 |
| `ERPSystem/WebViewController.swift` | WKWebView 封装与各项交互处理 |
| `ERPSystem/Info.plist` | 显示名「ERP系统」、权限与启动屏配置 |
| `tools/make_icon.py` | 构建时生成 1024 应用图标到 Assets |

## 安装到 iPhone

未签名 IPA 不能直接安装，需要自签：

1. **免费 Apple ID（推荐先试）**：电脑装 [Sideloadly](https://sideloadly.io/) 或 AltStore，连上 iPhone，把 IPA 拖进去，输入 Apple ID 和密码（会生成专用 App 密码），签名安装。
   - 免费账号签名有效期 **7 天**，到期需重新签名；最多同时 3 个自签 App
   - 首次需在 iPhone「设置 → 通用 → VPN与设备管理」信任开发者证书，并在「隐私与安全性 → 开发者模式」开启开发者模式（iOS 16+）
2. **付费 Apple Developer（$99/年）**：签名有效期 1 年，可 TestFlight / 上架。
3. 也可使用企业签名/巨魔商店等第三方渠道（取决于你的设备系统版本）。

> 仅自用/内部使用，无需上架 App Store。
