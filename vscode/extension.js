'use strict';
const vscode = require('vscode');
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');

function html(webview, ctx) {
  const nonce = crypto.randomBytes(16).toString('base64');
  let h = fs.readFileSync(path.join(ctx.extensionPath, 'media', 'totaler.html'), 'utf8');
  const csp = '<meta http-equiv="Content-Security-Policy" content="default-src \'none\'; style-src ' + webview.cspSource + ' \'unsafe-inline\'; script-src \'nonce-' + nonce + '\';">';
  const bridge = '<script nonce="' + nonce + '">(function(){const api=acquireVsCodeApi();try{Object.defineProperty(navigator,"clipboard",{configurable:true,value:{writeText:function(t){api.postMessage({type:"copy",text:t});return Promise.resolve();}}});}catch(e){}})();<\/script>';
  h = h.replace('<head>', '<head>' + csp).replace('<script>', bridge + '<script nonce="' + nonce + '">');
  return h;
}

function wire(webview, ctx) {
  webview.options = { enableScripts: true, localResourceRoots: [vscode.Uri.file(path.join(ctx.extensionPath, 'media'))] };
  webview.html = html(webview, ctx);
  webview.onDidReceiveMessage(async (m) => {
    if (m && m.type === 'copy' && typeof m.text === 'string') {
      await vscode.env.clipboard.writeText(m.text);
      vscode.window.setStatusBarMessage('Meal summary copied', 2500);
    }
  });
}

function activate(ctx) {
  ctx.subscriptions.push(vscode.window.registerWebviewViewProvider('bjsMealTotaler.view', {
    resolveWebviewView(view) { wire(view.webview, ctx); }
  }, { webviewOptions: { retainContextWhenHidden: true } }));
  ctx.subscriptions.push(vscode.commands.registerCommand('bjsMealTotaler.open', () => {
    const panel = vscode.window.createWebviewPanel('bjsMealTotaler.panel', "BJ's Meal Totaler", vscode.ViewColumn.Active, { enableScripts: true, retainContextWhenHidden: true });
    panel.iconPath = vscode.Uri.file(path.join(ctx.extensionPath, 'media', 'icon.png'));
    wire(panel.webview, ctx);
  }));
}
function deactivate() {}
module.exports = { activate, deactivate, _html: html };
