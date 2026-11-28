from antlr4 import *
if "." in __name__:
    from .BBxParser import BBxParser
else:
    from BBxParser import BBxParser

# This class defines a complete generic visitor for a parse tree produced by BBxParser.

class BBxParserVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by BBxParser#program.
    def visitProgram(self, ctx:BBxParser.ProgramContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#line.
    def visitLine(self, ctx:BBxParser.LineContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#lineNumber.
    def visitLineNumber(self, ctx:BBxParser.LineNumberContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#label.
    def visitLabel(self, ctx:BBxParser.LabelContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#statementList.
    def visitStatementList(self, ctx:BBxParser.StatementListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#assignStmt.
    def visitAssignStmt(self, ctx:BBxParser.AssignStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#printStmt.
    def visitPrintStmt(self, ctx:BBxParser.PrintStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#printFileStmt.
    def visitPrintFileStmt(self, ctx:BBxParser.PrintFileStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#writeRecordStmt.
    def visitWriteRecordStmt(self, ctx:BBxParser.WriteRecordStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#inputStmt.
    def visitInputStmt(self, ctx:BBxParser.InputStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#inputFileStmt.
    def visitInputFileStmt(self, ctx:BBxParser.InputFileStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#iolistStmt.
    def visitIolistStmt(self, ctx:BBxParser.IolistStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#ifInlineStmt.
    def visitIfInlineStmt(self, ctx:BBxParser.IfInlineStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#ifBlockStmt.
    def visitIfBlockStmt(self, ctx:BBxParser.IfBlockStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#elseStmt.
    def visitElseStmt(self, ctx:BBxParser.ElseStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#endifStmt.
    def visitEndifStmt(self, ctx:BBxParser.EndifStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#forStmt.
    def visitForStmt(self, ctx:BBxParser.ForStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#nextStmt.
    def visitNextStmt(self, ctx:BBxParser.NextStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#whileStmt.
    def visitWhileStmt(self, ctx:BBxParser.WhileStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#wendStmt.
    def visitWendStmt(self, ctx:BBxParser.WendStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#repeatStmt.
    def visitRepeatStmt(self, ctx:BBxParser.RepeatStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#untilStmt.
    def visitUntilStmt(self, ctx:BBxParser.UntilStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#switchStmt.
    def visitSwitchStmt(self, ctx:BBxParser.SwitchStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#defaultStmt.
    def visitDefaultStmt(self, ctx:BBxParser.DefaultStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#caseStmt.
    def visitCaseStmt(self, ctx:BBxParser.CaseStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#breakStmt.
    def visitBreakStmt(self, ctx:BBxParser.BreakStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#swendStmt.
    def visitSwendStmt(self, ctx:BBxParser.SwendStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#gotoStmt.
    def visitGotoStmt(self, ctx:BBxParser.GotoStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#gosubStmt.
    def visitGosubStmt(self, ctx:BBxParser.GosubStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#returnStmt.
    def visitReturnStmt(self, ctx:BBxParser.ReturnStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#onStmt.
    def visitOnStmt(self, ctx:BBxParser.OnStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#dimStmt.
    def visitDimStmt(self, ctx:BBxParser.DimStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#readDataStmt.
    def visitReadDataStmt(self, ctx:BBxParser.ReadDataStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#exittoStmt.
    def visitExittoStmt(self, ctx:BBxParser.ExittoStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#readFileStmt.
    def visitReadFileStmt(self, ctx:BBxParser.ReadFileStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#readRecordStmt.
    def visitReadRecordStmt(self, ctx:BBxParser.ReadRecordStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#dataStmt.
    def visitDataStmt(self, ctx:BBxParser.DataStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#restoreStmt.
    def visitRestoreStmt(self, ctx:BBxParser.RestoreStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#openStmt.
    def visitOpenStmt(self, ctx:BBxParser.OpenStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#serialStmt.
    def visitSerialStmt(self, ctx:BBxParser.SerialStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#mkeyedStmt.
    def visitMkeyedStmt(self, ctx:BBxParser.MkeyedStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#closeStmt.
    def visitCloseStmt(self, ctx:BBxParser.CloseStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#removeStmt.
    def visitRemoveStmt(self, ctx:BBxParser.RemoveStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#seterrStmt.
    def visitSeterrStmt(self, ctx:BBxParser.SeterrStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#retryStmt.
    def visitRetryStmt(self, ctx:BBxParser.RetryStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#precisionStmt.
    def visitPrecisionStmt(self, ctx:BBxParser.PrecisionStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#defInlineStmt.
    def visitDefInlineStmt(self, ctx:BBxParser.DefInlineStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#defBlockStmt.
    def visitDefBlockStmt(self, ctx:BBxParser.DefBlockStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#fnendStmt.
    def visitFnendStmt(self, ctx:BBxParser.FnendStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#fnerrStmt.
    def visitFnerrStmt(self, ctx:BBxParser.FnerrStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#endStmt.
    def visitEndStmt(self, ctx:BBxParser.EndStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#stopStmt.
    def visitStopStmt(self, ctx:BBxParser.StopStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#callStmt.
    def visitCallStmt(self, ctx:BBxParser.CallStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#enterStmt.
    def visitEnterStmt(self, ctx:BBxParser.EnterStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#exitStmt.
    def visitExitStmt(self, ctx:BBxParser.ExitStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#runStmt.
    def visitRunStmt(self, ctx:BBxParser.RunStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#releaseStmt.
    def visitReleaseStmt(self, ctx:BBxParser.ReleaseStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#resetStmt.
    def visitResetStmt(self, ctx:BBxParser.ResetStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#waitStmt.
    def visitWaitStmt(self, ctx:BBxParser.WaitStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#callAll.
    def visitCallAll(self, ctx:BBxParser.CallAllContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#callOpt.
    def visitCallOpt(self, ctx:BBxParser.CallOptContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#callVal.
    def visitCallVal(self, ctx:BBxParser.CallValContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#enterAll.
    def visitEnterAll(self, ctx:BBxParser.EnterAllContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#enterOpt.
    def visitEnterOpt(self, ctx:BBxParser.EnterOptContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#enterVar.
    def visitEnterVar(self, ctx:BBxParser.EnterVarContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#createArgs.
    def visitCreateArgs(self, ctx:BBxParser.CreateArgsContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#createArg.
    def visitCreateArg(self, ctx:BBxParser.CreateArgContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#target.
    def visitTarget(self, ctx:BBxParser.TargetContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#paramList.
    def visitParamList(self, ctx:BBxParser.ParamListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#dataItem.
    def visitDataItem(self, ctx:BBxParser.DataItemContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#exprList.
    def visitExprList(self, ctx:BBxParser.ExprListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#fnEnd.
    def visitFnEnd(self, ctx:BBxParser.FnEndContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#printList.
    def visitPrintList(self, ctx:BBxParser.PrintListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#printItem.
    def visitPrintItem(self, ctx:BBxParser.PrintItemContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#mnemonic.
    def visitMnemonic(self, ctx:BBxParser.MnemonicContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#atPos.
    def visitAtPos(self, ctx:BBxParser.AtPosContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#inputList.
    def visitInputList(self, ctx:BBxParser.InputListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#inVar.
    def visitInVar(self, ctx:BBxParser.InVarContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#inAll.
    def visitInAll(self, ctx:BBxParser.InAllContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#inSkip.
    def visitInSkip(self, ctx:BBxParser.InSkipContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#inIol.
    def visitInIol(self, ctx:BBxParser.InIolContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#inMnemonic.
    def visitInMnemonic(self, ctx:BBxParser.InMnemonicContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#inAt.
    def visitInAt(self, ctx:BBxParser.InAtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#inText.
    def visitInText(self, ctx:BBxParser.InTextContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#verifyMatch.
    def visitVerifyMatch(self, ctx:BBxParser.VerifyMatchContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#verifyLen.
    def visitVerifyLen(self, ctx:BBxParser.VerifyLenContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#verifyRange.
    def visitVerifyRange(self, ctx:BBxParser.VerifyRangeContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#ioOpts.
    def visitIoOpts(self, ctx:BBxParser.IoOptsContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#ioOpt.
    def visitIoOpt(self, ctx:BBxParser.IoOptContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#arrayLvalue.
    def visitArrayLvalue(self, ctx:BBxParser.ArrayLvalueContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#substrLvalue.
    def visitSubstrLvalue(self, ctx:BBxParser.SubstrLvalueContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#fieldLvalue.
    def visitFieldLvalue(self, ctx:BBxParser.FieldLvalueContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#varLvalue.
    def visitVarLvalue(self, ctx:BBxParser.VarLvalueContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#lvalueList.
    def visitLvalueList(self, ctx:BBxParser.LvalueListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#dimRange.
    def visitDimRange(self, ctx:BBxParser.DimRangeContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#dimArray.
    def visitDimArray(self, ctx:BBxParser.DimArrayContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#dimString.
    def visitDimString(self, ctx:BBxParser.DimStringContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#dimTemplate.
    def visitDimTemplate(self, ctx:BBxParser.DimTemplateContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#unaryExpr.
    def visitUnaryExpr(self, ctx:BBxParser.UnaryExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#primaryExpr.
    def visitPrimaryExpr(self, ctx:BBxParser.PrimaryExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#powExpr.
    def visitPowExpr(self, ctx:BBxParser.PowExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#mulExpr.
    def visitMulExpr(self, ctx:BBxParser.MulExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#addExpr.
    def visitAddExpr(self, ctx:BBxParser.AddExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#cmpExpr.
    def visitCmpExpr(self, ctx:BBxParser.CmpExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#logicExpr.
    def visitLogicExpr(self, ctx:BBxParser.LogicExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#numberLit.
    def visitNumberLit(self, ctx:BBxParser.NumberLitContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#stringLit.
    def visitStringLit(self, ctx:BBxParser.StringLitContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#hexLit.
    def visitHexLit(self, ctx:BBxParser.HexLitContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#maskCall.
    def visitMaskCall(self, ctx:BBxParser.MaskCallContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#userFnCall.
    def visitUserFnCall(self, ctx:BBxParser.UserFnCallContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#callOrSubstr.
    def visitCallOrSubstr(self, ctx:BBxParser.CallOrSubstrContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#arrayElem.
    def visitArrayElem(self, ctx:BBxParser.ArrayElemContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#fieldRef.
    def visitFieldRef(self, ctx:BBxParser.FieldRefContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#variable.
    def visitVariable(self, ctx:BBxParser.VariableContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BBxParser#parens.
    def visitParens(self, ctx:BBxParser.ParensContext):
        return self.visitChildren(ctx)



del BBxParser