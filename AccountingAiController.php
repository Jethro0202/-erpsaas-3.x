<?php
namespace App\Http\Controllers;
use App\Services\AccountingAiClient;
use Illuminate\Http\Request;
use Illuminate\Support\Str;
class AccountingAiController extends Controller {
  public function store(Request $request, AccountingAiClient $ai) {
    $data = $request->validate([
      'document_text' => ['required','string','max:200000'],
      'chart_of_accounts' => ['array'],
    ]);
    // Idempotency: same key never posts twice (step 7 of the workflow).
    $key = $request->header('Idempotency-Key', (string) Str::uuid());
    $result = $ai->process([
      'tenant_id' => $request->user()->tenant_id,   // from session, never client
      'document_text' => $data['document_text'],
      'chart_of_accounts' => $data['chart_of_accounts'] ?? [],
      'idempotency_key' => $key,
    ]);
    // Human approval (step 6): save as DRAFT only. Posting is a separate,
    // permission-checked action in the Laravel accounting engine.
    return response()->json(['status'=>'draft','idempotency_key'=>$key,'result'=>$result]);
  }
}
