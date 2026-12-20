Attribute VB_Name = "modOutlookDraftSafe"
Option Explicit

' Pure-ASCII Outlook VBA Starter (Draft-First Safety Pattern).
' - Zero hardcoded personal addresses, secrets, or tokens.
' - Always resolves an explicit Outlook Account (never relies on default store).
' - Defaults to draft.Display for human review before sending.
' - Writes a compact local CSV dispatch log for anti-spam rate auditing.

Private Const MAX_BATCH_WARN As Long = 50
Private Const DEFAULT_LOG_FILE As String = "outlook_dispatch_audit.csv"

Public Sub CreateSafeDraft( _
    ByVal senderSmtp As String, _
    ByVal recipientTo As String, _
    ByVal subjectText As String, _
    ByVal htmlBodyText As String, _
    Optional ByVal attachmentPath As String = "", _
    Optional ByVal ccList As String = "", _
    Optional ByVal sendImmediately As Boolean = False)

    Dim olApp As Object
    Dim olMail As Object
    Dim olAccount As Object
    Dim logPath As String

    On Error GoTo ErrHandler

    If Len(Trim$(senderSmtp)) = 0 Or InStr(senderSmtp, "@") = 0 Then
        Err.Raise vbObjectError + 101, "CreateSafeDraft", "Explicit senderSmtp address is required."
    End If
    If Len(Trim$(recipientTo)) = 0 Or InStr(recipientTo, "@") = 0 Then
        Err.Raise vbObjectError + 102, "CreateSafeDraft", "Valid recipientTo address is required."
    End If

    Set olApp = CreateObject("Outlook.Application")
    Set olAccount = FindOutlookAccountBySmtp(olApp, senderSmtp)
    If olAccount Is Nothing Then
        Err.Raise vbObjectError + 103, "CreateSafeDraft", _
            "Requested sender account not configured in Outlook: " & senderSmtp
    End If

    Set olMail = olApp.CreateItem(0) ' 0 = olMailItem
    With olMail
        .SendUsingAccount = olAccount
        .To = recipientTo
        If Len(Trim$(ccList)) > 0 Then .CC = ccList
        .Subject = subjectText
        .HTMLBody = htmlBodyText
        If Len(Trim$(attachmentPath)) > 0 Then
            If Len(Dir$(attachmentPath)) = 0 Then
                Err.Raise vbObjectError + 104, "CreateSafeDraft", _
                    "Attachment not found: " & attachmentPath
            End If
            .Attachments.Add attachmentPath
        End If

        logPath = Environ$("TEMP") & "\" & DEFAULT_LOG_FILE
        If sendImmediately Then
            ' Explicit opt-in only; verify anti-spam cadence before calling Send!
            .Save
            .Send
            Call AppendDispatchLog(logPath, "SENT", senderSmtp, recipientTo, subjectText)
        Else
            ' Default safe path: save draft and display for human sign-off
            .Save
            .Display False
            Call AppendDispatchLog(logPath, "DRAFT", senderSmtp, recipientTo, subjectText)
        End If
    End With

CleanExit:
    Set olMail = Nothing
    Set olAccount = Nothing
    Set olApp = Nothing
    Exit Sub

ErrHandler:
    MsgBox "Safe Outlook draft failed (" & Err.Number & "): " & Err.Description, _
           vbCritical, "Outlook Draft Guard"
    Resume CleanExit
End Sub

Public Function FindOutlookAccountBySmtp(ByVal olApp As Object, ByVal targetSmtp As String) As Object
    Dim acc As Object
    Dim normalizedTarget As String
    normalizedTarget = LCase$(Trim$(targetSmtp))

    For Each acc In olApp.Session.Accounts
        If LCase$(Trim$(CStr(acc.SmtpAddress))) = normalizedTarget Then
            Set FindOutlookAccountBySmtp = acc
            Exit Function
        End If
    Next acc
    Set FindOutlookAccountBySmtp = Nothing
End Function

Public Function CheckBatchThrottle(ByVal plannedCount As Long) As Boolean
    If plannedCount > MAX_BATCH_WARN Then
        CheckBatchThrottle = (MsgBox( _
            "Batch size is " & plannedCount & " messages (threshold " & MAX_BATCH_WARN & ")." & vbCrLf & _
            "Proceed in Draft mode and stagger delivery to avoid spam filters?", _
            vbYesNo + vbExclamation, "Anti-Spam Throttle Guard") = vbYes)
    Else
        CheckBatchThrottle = True
    End If
End Function

Private Sub AppendDispatchLog( _
    ByVal logPath As String, _
    ByVal actionTag As String, _
    ByVal senderSmtp As String, _
    ByVal recipientTo As String, _
    ByVal subjectText As String)

    Dim fNum As Integer
    Dim needsHeader As Boolean
    Dim lineText As String

    On Error GoTo LogErr
    needsHeader = (Len(Dir$(logPath)) = 0)
    fNum = FreeFile
    Open logPath For Append As #fNum
    If needsHeader Then
        Print #fNum, "timestamp_utc,action,sender,recipient,subject"
    End If
    lineText = Chr$(34) & Format$(Now, "yyyy-mm-dd hh:nn:ss") & Chr$(34) & "," & _
               Chr$(34) & CsvSafe(actionTag) & Chr$(34) & "," & _
               Chr$(34) & CsvSafe(senderSmtp) & Chr$(34) & "," & _
               Chr$(34) & CsvSafe(recipientTo) & Chr$(34) & "," & _
               Chr$(34) & CsvSafe(subjectText) & Chr$(34)
    Print #fNum, lineText
LogErr:
    If fNum > 0 Then Close #fNum
End Sub

Private Function CsvSafe(ByVal rawText As String) As String
    CsvSafe = Replace$(Replace$(Replace$(rawText, vbCr, " "), vbLf, " "), Chr$(34), Chr$(34) & Chr$(34))
End Function
