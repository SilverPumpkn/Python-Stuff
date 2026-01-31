while(1 -eq 1){
  $wshell=New-Object -ComObject wscript.shell;
  $wshell.AppActivate('Microsoft Edge');
  Sleep 5;
  $wshell.SendKeys('^{PGDN}');
}