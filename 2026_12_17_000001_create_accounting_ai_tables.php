<?php
use Illuminate\Database\Migrations\Migration;
use Illuminate\Database\Schema\Blueprint;
use Illuminate\Support\Facades\Schema;
return new class extends Migration {
  public function up(): void {
    Schema::create('accounting_ai_drafts', function (Blueprint $t) {
      $t->id(); $t->foreignId('tenant_id')->index(); $t->foreignId('user_id');
      $t->string('idempotency_key')->unique();
      $t->string('decision'); $t->unsignedTinyInteger('risk_score')->default(0);
      $t->json('agent1'); $t->json('agent2'); $t->json('agent3');
      $t->string('status')->default('draft'); // draft|approved|posted|rejected
      $t->timestamps();
      $t->index(['tenant_id','status']);
    });
    Schema::create('accounting_audit_log', function (Blueprint $t) {
      $t->id(); $t->foreignId('tenant_id')->index(); $t->foreignId('user_id')->nullable();
      $t->string('action'); $t->json('details')->nullable();
      $t->string('ip_address',45)->nullable(); $t->timestamps();
    });
  }
  public function down(): void {
    Schema::dropIfExists('accounting_audit_log');
    Schema::dropIfExists('accounting_ai_drafts');
  }
};
