import { ConflictException, Injectable, UnauthorizedException } from '@nestjs/common';
import { JwtService } from '@nestjs/jwt';
import { InjectRepository } from '@nestjs/typeorm';
import { Repository } from 'typeorm';
import * as bcrypt from 'bcrypt';

import { User } from './user.entity';

export interface RegisterDto { email: string; password: string; }
export interface LoginDto { email: string; password: string; }

@Injectable()
export class AuthService {
  constructor(
    @InjectRepository(User) private readonly users: Repository<User>,
    private readonly jwt: JwtService,
  ) {}

  async register(_dto: RegisterDto): Promise<{ id: string; email: string }> {
    throw new Error('not implemented');
  }

  async login(_dto: LoginDto): Promise<{ access_token: string }> {
    throw new Error('not implemented');
  }
}
