import { Test } from '@nestjs/testing';
import { ConflictException, UnauthorizedException } from '@nestjs/common';
import { JwtService } from '@nestjs/jwt';
import { getRepositoryToken } from '@nestjs/typeorm';
import * as bcrypt from 'bcrypt';

import { AuthService } from './auth.service';
import { User } from './user.entity';

describe('AuthService', () => {
  let service: AuthService;
  let users: { findOne: jest.Mock; save: jest.Mock; create: jest.Mock };
  let jwt: { sign: jest.Mock };

  beforeEach(async () => {
    users = {
      findOne: jest.fn(),
      save: jest.fn(),
      create: jest.fn((x) => x),
    };
    jwt = { sign: jest.fn().mockReturnValue('signed-jwt') };

    const module = await Test.createTestingModule({
      providers: [
        AuthService,
        { provide: getRepositoryToken(User), useValue: users },
        { provide: JwtService, useValue: jwt },
      ],
    }).compile();

    service = module.get(AuthService);
  });

  describe('register', () => {
    it('hashes password and saves user', async () => {
      users.findOne.mockResolvedValue(null);
      users.save.mockImplementation(async (u) => ({ ...u, id: 'u1' }));

      const result = await service.register({
        email: 'a@b.c',
        password: 'secret123',
      });

      expect(result).toEqual({ id: 'u1', email: 'a@b.c' });
      const saved = users.save.mock.calls[0][0];
      expect(saved.email).toBe('a@b.c');
      expect(saved.passwordHash).not.toBe('secret123');
      expect(await bcrypt.compare('secret123', saved.passwordHash)).toBe(true);
    });

    it('rejects duplicate email', async () => {
      users.findOne.mockResolvedValue({ id: 'u1', email: 'a@b.c' });
      await expect(
        service.register({ email: 'a@b.c', password: 'secret123' }),
      ).rejects.toBeInstanceOf(ConflictException);
    });
  });

  describe('login', () => {
    it('returns jwt on valid credentials', async () => {
      const hash = await bcrypt.hash('secret123', 4);
      users.findOne.mockResolvedValue({
        id: 'u1',
        email: 'a@b.c',
        passwordHash: hash,
        roles: ['player'],
      });

      const result = await service.login({ email: 'a@b.c', password: 'secret123' });

      expect(result).toEqual({ access_token: 'signed-jwt' });
      expect(jwt.sign).toHaveBeenCalledWith({
        sub: 'u1',
        email: 'a@b.c',
        roles: ['player'],
      });
    });

    it('rejects wrong password', async () => {
      const hash = await bcrypt.hash('secret123', 4);
      users.findOne.mockResolvedValue({
        id: 'u1',
        email: 'a@b.c',
        passwordHash: hash,
        roles: ['player'],
      });
      await expect(
        service.login({ email: 'a@b.c', password: 'wrong' }),
      ).rejects.toBeInstanceOf(UnauthorizedException);
    });

    it('rejects unknown email', async () => {
      users.findOne.mockResolvedValue(null);
      await expect(
        service.login({ email: 'x@y.z', password: 'secret123' }),
      ).rejects.toBeInstanceOf(UnauthorizedException);
    });
  });
});
